import streamlit as st
from datetime import datetime, date
import json
import os

DATA_FILE = "cashup_history_web.json"
DEFAULT_CHARGES = [1.80, 2.80, 3.80, 4.80]

# --- Helpers ---
def parse_amount(s):
    try:
        s = str(s).replace('£', '').replace(',', '.').strip()
        return float(s)
    except Exception:
        return 0.0

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"history": [], "settings": {"charges": DEFAULT_CHARGES}, "daily_online": {}}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def get_charges(data):
    return data.get("settings", {}).get("charges", DEFAULT_CHARGES)

def set_charges(data, charges):
    data.setdefault("settings", {})["charges"] = charges
    save_data(data)

def get_daily_online(data, day_key):
    return float(data.get("daily_online", {}).get(day_key, 0.0))

def set_daily_online(data, day_key, amount):
    data.setdefault("daily_online", {})[day_key] = amount
    save_data(data)

# --- Streamlit Page Config ---
st.set_page_config(page_title="Inam's Cash-Up", layout="wide", initial_sidebar_state="collapsed")

# --- Enhanced Mobile-First CSS Styling ---
st.markdown(
    """
    <style>
    /* Set root font sizing for mobile-first approach */
    * {
        box-sizing: border-box;
    }
    
    /* Main background */
    [data-testid="stAppViewContainer"] {
        background-color: #f0f2f6;
        padding: 0;
    }
    
    [data-testid="stMainBlockContainer"] {
        background-color: #ffffff;
        padding: 12px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        max-width: 100%;
    }
    
    /* Headers - Mobile First */
    h1 {
        color: #1f77b4;
        text-align: center;
        font-weight: 800;
        font-size: 1.8em;
        margin: 12px 0;
        padding: 8px;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.05);
        word-wrap: break-word;
    }
    
    h2 {
        color: #2c5aa0;
        border-bottom: 3px solid #1f77b4;
        padding-bottom: 10px;
        margin: 20px 0 12px 0;
        font-size: 1.3em;
        word-wrap: break-word;
    }
    
    h3 {
        color: #1f77b4;
        font-weight: 700;
        font-size: 1.1em;
        margin: 12px 0 8px 0;
        word-wrap: break-word;
    }
    
    /* Text visibility - larger on mobile */
    body, p, span, div, label {
        color: #2c2c2c !important;
        font-size: 1em !important;
        word-wrap: break-word;
        overflow-wrap: break-word;
    }
    
    .stMarkdown {
        color: #2c2c2c !important;
        font-size: 1.05em !important;
    }
    
    /* Buttons - Touch friendly (48px minimum tap target) */
    .stButton>button {
        background: linear-gradient(90deg, #1f77b4 0%, #2c5aa0 100%);
        color: white !important;
        font-weight: 600;
        border: none;
        border-radius: 8px;
        padding: 14px 16px;
        min-height: 48px;
        width: 100%;
        transition: all 0.3s ease;
        box-shadow: 0 2px 6px rgba(31, 119, 180, 0.3);
        font-size: 1em !important;
        margin-bottom: 8px;
        cursor: pointer;
        touch-action: manipulation;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(31, 119, 180, 0.4);
        background: linear-gradient(90deg, #2c5aa0 0%, #1f4d8a 100%) !important;
    }
    
    .stButton>button:active {
        transform: translateY(0px);
        box-shadow: 0 2px 4px rgba(31, 119, 180, 0.3);
    }
    
    /* Metrics - Stacked on mobile */
    .stMetric {
        background: linear-gradient(135deg, #f5f7fa 0%, #ffffff 100%);
        padding: 12px;
        border-radius: 10px;
        border-left: 4px solid #1f77b4;
        box-shadow: 0 1px 4px rgba(0,0,0,0.08);
        margin-bottom: 8px;
    }
    
    .stMetric [data-testid="stMetricValue"] {
        font-size: 1.4em !important;
        font-weight: bold !important;
    }
    
    .stMetric [data-testid="stMetricLabel"] {
        font-size: 0.95em !important;
    }
    
    /* Expanders - Full width */
    .stExpander {
        border: 1px solid #ddd;
        border-radius: 8px;
        background-color: #ffffff;
        margin-bottom: 8px;
    }
    
    .streamlit-expanderHeader {
        background-color: #f8f9fa;
        border-radius: 8px;
        border: 1px solid #ddd;
        padding: 12px;
    }
    
    /* Tables */
    .stTable {
        background-color: #ffffff;
        border-radius: 8px;
        box-shadow: 0 1px 4px rgba(0,0,0,0.08);
        font-size: 0.95em !important;
        overflow-x: auto;
    }
    
    thead {
        background-color: #1f77b4;
        color: white !important;
    }
    
    tbody tr:hover {
        background-color: #f0f7ff !important;
    }
    
    /* Input fields - Touch friendly */
    .stTextInput input, .stNumberInput input, .stSelectbox select {
        background-color: #ffffff !important;
        border: 2px solid #ddd !important;
        border-radius: 6px !important;
        color: #2c2c2c !important;
        padding: 12px !important;
        font-size: 1em !important;
        min-height: 44px !important;
        width: 100% !important;
    }
    
    .stTextInput label, .stNumberInput label, .stSelectbox label {
        font-size: 1em !important;
        font-weight: 600 !important;
        margin-bottom: 6px !important;
        display: block !important;
    }
    
    .stTextInput input::placeholder, .stNumberInput input::placeholder {
        color: #999 !important;
        font-size: 0.95em !important;
    }
    
    .stTextInput input:focus, .stNumberInput input:focus, .stSelectbox select:focus {
        border-color: #1f77b4 !important;
        box-shadow: 0 0 0 0.2rem rgba(31, 119, 180, 0.15) !important;
        outline: none !important;
    }
    
    .stSelectbox [data-baseweb="select"] {
        background-color: #ffffff !important;
    }
    
    /* Checkboxes - Better touch targets */
    .stCheckbox {
        padding: 10px 0;
        margin: 6px 0;
    }
    
    .stCheckbox>label {
        color: #2c2c2c !important;
        font-weight: 500;
        font-size: 1em !important;
        padding: 8px;
        display: flex;
        align-items: center;
        min-height: 44px;
    }
    
    /* Radio buttons */
    .stRadio {
        padding: 12px 0;
        margin: 6px 0;
    }
    
    .stRadio>label {
        color: #2c2c2c !important;
        font-weight: 500;
        font-size: 1em !important;
        padding: 8px;
        min-height: 44px;
        display: flex;
        align-items: center;
    }
    
    /* Messages */
    .stSuccess {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 6px;
        color: #155724 !important;
        padding: 12px;
        margin-bottom: 8px;
        font-size: 0.95em !important;
    }
    
    .stError {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        border-radius: 6px;
        color: #721c24 !important;
        padding: 12px;
        margin-bottom: 8px;
    }
    
    .stWarning {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        border-radius: 6px;
        color: #856404 !important;
        padding: 12px;
        margin-bottom: 8px;
    }
    
    .stInfo {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 6px;
        color: #0c5460 !important;
        padding: 12px;
        margin-bottom: 8px;
        font-size: 0.95em !important;
    }
    
    /* Column layouts - stack on mobile */
    [data-testid="column"] {
        width: 100% !important;
        margin-bottom: 8px;
    }
    
    /* Hide horizontal scrolling */
    body {
        overflow-x: hidden;
        width: 100%;
    }
    
    /* Responsive for tablets and above */
    @media (min-width: 600px) {
        [data-testid="stMainBlockContainer"] {
            padding: 20px;
        }
        
        h1 {
            font-size: 2.2em;
        }
        
        h2 {
            font-size: 1.5em;
        }
        
        body, p, span, div, label {
            font-size: 1.05em !important;
        }
        
        .stButton>button {
            padding: 14px 20px;
            font-size: 0.95em !important;
        }
        
        .stMetric [data-testid="stMetricValue"] {
            font-size: 1.6em !important;
        }
    }
    
    /* Desktop optimizations */
    @media (min-width: 960px) {
        h1 {
            font-size: 2.4em;
            margin-bottom: 8px;
        }
        
        h2 {
            font-size: 1.6em;
        }
        
        h3 {
            font-size: 1.2em;
        }
        
        [data-testid="stMainBlockContainer"] {
            padding: 24px;
            max-width: 1200px;
            margin: 0 auto;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("💰 Inam's Cash-Up")
st.markdown("---")

# --- Load Data ---
data = load_data()
charges = get_charges(data)

# --- Session state for entries ---
if "entries" not in st.session_state:
    st.session_state.entries = []
if "mode" not in st.session_state:
    st.session_state.mode = "delivery"
if "pending_order" not in st.session_state:
    st.session_state.pending_order = None
if "order_value_key" not in st.session_state:
    st.session_state.order_value_key = 0

# --- Mode Toggle ---
st.subheader("📋 Entry Mode")
mode = st.radio(
    "Choose entry mode:",
    options=["Delivery (enter order)", "Online (paid, delivery only)"],
    index=0 if st.session_state.mode == "delivery" else 1,
    horizontal=False,
    label_visibility="collapsed"
)
st.session_state.mode = "delivery" if mode.startswith("Delivery") else "online"

# --- Entry Form ---
st.markdown("### ➕ Add Entry")
order_value_input = ""
if st.session_state.mode == "delivery":
    order_value_input = st.text_input(
        "Order Value (£)", 
        key=f"order_value_{st.session_state.order_value_key}", 
        placeholder="Enter amount",
        help="Enter the order amount, then click a delivery charge button below"
    )
else:
    order_value_input = "0"

# Parse the input value and show delivery buttons
try:
    if order_value_input and order_value_input.strip():
        ov = parse_amount(order_value_input)
        if ov > 0 or st.session_state.mode == "online":
            st.session_state.pending_order = ov
        else:
            st.session_state.pending_order = None
    else:
        st.session_state.pending_order = None
except Exception:
    st.session_state.pending_order = None

# --- Delivery Charge Button Selection ---
if st.session_state.pending_order is not None:
    st.markdown("### 💳 Select Delivery Charge")
    st.info(f"💡 Order amount: **£{st.session_state.pending_order:.2f}** - Choose delivery charge:")
    charge_cols = st.columns(len(charges))
    for i, ch in enumerate(charges):
        with charge_cols[i]:
            if st.button(
                f"£{ch:.2f}", 
                key=f"charge_btn_{ch}_{st.session_state.pending_order}_{st.session_state.order_value_key}",
                use_container_width=True
            ):
                # Add entry to session
                st.session_state.entries.append({
                    "time": datetime.now().strftime("%H:%M:%S"),
                    "order_value": st.session_state.pending_order,
                    "delivery_charge": ch,
                    "is_online": False
                })
                # Clear the input and pending order
                st.session_state.pending_order = None
                st.session_state.order_value_key += 1
                st.success(f"✅ Saved: Order £{st.session_state.entries[-1]['order_value']:.2f} + Delivery £{ch:.2f}")
                st.rerun()

# --- Quick Online Buttons ---
st.markdown("### ⚡ Quick Online Entry")
quick_cols = st.columns(len(charges))
for i, ch in enumerate(charges):
    with quick_cols[i]:
        if st.button(f"£{ch:.2f}", key=f"quick_online_{ch}_{st.session_state.order_value_key}", use_container_width=True):
            st.session_state.entries.append({
                "time": datetime.now().strftime("%H:%M:%S"),
                "order_value": 0.0,
                "delivery_charge": ch,
                "is_online": True
            })
            st.success(f"✅ Online £{ch:.2f} added!")
            st.rerun()

# --- Edit Charges ---
with st.expander("⚙️ Edit Delivery Charges"):
    new_charges = st.text_input(
        "Charges (comma separated)", 
        value="",
        placeholder=",".join(f"{c:.2f}" for c in charges),
        key="charges_input"
    )
    if st.button("💾 Save Charges", use_container_width=True):
        try:
            if new_charges.strip():
                parts = [float(p.strip()) for p in new_charges.split(',') if p.strip() != '']
                if not parts:
                    raise ValueError("No charges entered")
                set_charges(data, parts)
                st.success("✅ Charges updated!")
                st.rerun()
            else:
                st.warning("⚠️ Please enter charges")
        except Exception as e:
            st.error(f"❌ {str(e)}")

# --- Entries Table ---
st.markdown("### 📋 Today's Entries")
if st.session_state.entries:
    table_data = []
    for e in st.session_state.entries:
        table_data.append({
            "Time": e["time"],
            "Order": f"£{e['order_value']:.2f}" if not e["is_online"] else "—",
            "Charge": f"£{e['delivery_charge']:.2f}",
            "Online": "✅ Yes" if e["is_online"] else "❌ No"
        })
    st.table(table_data)
    
    colu1, colu2 = st.columns(2)
    with colu1:
        if st.button("↩️ Undo Last", use_container_width=True):
            if st.session_state.entries:
                removed = st.session_state.entries.pop()
                st.info(f"↩️ Removed: £{removed['delivery_charge']:.2f}")
            else:
                st.warning("⚠️ No entries to undo")
    
    with colu2:
        if st.button("🗑️ Clear All", use_container_width=True):
            st.session_state.entries = []
            st.success("✅ All entries cleared!")
else:
    st.info("📭 No entries yet.")

# --- Stats ---
def breakdown(entries, online=None):
    d = {}
    for e in entries:
        if online is None or e["is_online"] == online:
            k = f"{e['delivery_charge']:.2f}"
            d[k] = d.get(k, 0) + 1
    return d

orders_total = sum(e["order_value"] for e in st.session_state.entries if not e["is_online"])
deliveries_total = sum(e["delivery_charge"] for e in st.session_state.entries)
online_total = sum(e["delivery_charge"] for e in st.session_state.entries if e["is_online"])
other_total = sum(e["delivery_charge"] for e in st.session_state.entries if not e["is_online"])

st.markdown("### 📊 Today's Summary")
# Mobile-friendly: Show 2 columns on mobile, 4 on desktop
summary_cols = st.columns(2)
with summary_cols[0]:
    st.metric("Entries", len(st.session_state.entries))
    st.metric("Orders", f"£{orders_total:.2f}")
with summary_cols[1]:
    st.metric("All Deliveries", f"£{deliveries_total:.2f}")
    st.metric("Online", f"£{online_total:.2f}")

st.markdown(f"**🚗 Other Deliveries:** £{other_total:.2f}")

ob = breakdown(st.session_state.entries, online=True)
if ob:
    st.markdown("**🌐 Online Breakdown:** " + "; ".join([f"£{k}×{v}" for k, v in sorted(ob.items())]))
ob2 = breakdown(st.session_state.entries, online=False)
if ob2:
    st.markdown("**🚗 Other Breakdown:** " + "; ".join([f"£{k}×{v}" for k, v in sorted(ob2.items())]))

# --- Save Online for Today ---
if st.button("💾 Save Today's Online Total", use_container_width=True):
    today = date.today().strftime('%Y-%m-%d')
    amt = online_total
    if amt == 0:
        st.warning("⚠️ No online deliveries to save.")
    else:
        set_daily_online(data, today, amt)
        st.success(f"✅ Online: £{amt:.2f} saved for today.")

# --- Cash-Up Calculation ---
st.header("💰 Cash-Up")
if st.session_state.entries:
    st.write(f"**Orders Total:** £{orders_total:.2f}")
    st.write(f"**Float:** +£20.00")
    st.write(f"**Online Deliveries:** -£{online_total:.2f}")
    st.write(f"**Other Deliveries:** -£{other_total:.2f}")
    
    # Mobile-friendly input layout
    st.markdown("---")
    shift_input = st.text_input(
        "Shift Deduction (£)", 
        value="",
        placeholder="0.00",
        key="shift_input",
        help="Enter shift deduction amount (leave empty for 0)"
    )
    additional_input = st.text_input(
        "Additional Deduction (£)", 
        value="",
        placeholder="0.00",
        key="additional_input",
        help="Enter additional deduction amount (leave empty for 0)"
    )
    
    # Parse inputs
    try:
        shift = float(shift_input) if shift_input.strip() else 0.0
    except:
        shift = 0.0
    
    try:
        additional = float(additional_input) if additional_input.strip() else 0.0
    except:
        additional = 0.0

    today_key = date.today().strftime('%Y-%m-%d')
    saved_online_amount = get_daily_online(data, today_key)
    include_saved = False
    if saved_online_amount > 0:
        include_saved = st.checkbox(f"Include saved online (£{saved_online_amount:.2f}) in deductions?", value=False)
    clear_after = st.checkbox("Clear entries after cash-up", value=False)

    final = orders_total + 20.0 - deliveries_total - shift - additional
    if include_saved:
        final -= saved_online_amount

    st.markdown(f'<h3 style="text-align:center; color: #28a745; font-size: 1.9em; margin: 15px 0;">🎯 Final Total: £{final:.2f}</h3>', unsafe_allow_html=True)

    if st.button("✅ CASH UP - Finish & Calculate", use_container_width=True):
        snapshot = {
            "date": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "entries": st.session_state.entries,
            "orders_total": orders_total,
            "deliveries_total": deliveries_total,
            "online_total": online_total,
            "other_total": other_total,
            "shift": shift,
            "additional": additional,
            "final": final,
            "saved_online_included": include_saved,
            "saved_online_amount": saved_online_amount,
            "entry_count": len(st.session_state.entries),
            "breakdown": breakdown(st.session_state.entries),
            "online_breakdown": breakdown(st.session_state.entries, online=True),
            "other_breakdown": breakdown(st.session_state.entries, online=False),
        }
        data["history"].append(snapshot)
        save_data(data)
        if clear_after:
            st.session_state.entries = []
        st.balloons()
        st.success("✅ Cash-up saved!")
        st.markdown(f'<h2 style="text-align:center; color: #28a745; font-size: 2em; margin: 15px 0;">✅ FINAL TOTAL: £{final:.2f}</h2>', unsafe_allow_html=True)
        
        # --- Detailed Breakdown ---
        st.markdown("---")
        st.markdown("## 📊 Cash-Up Summary")
        
        # Main summary boxes
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Entries", len(st.session_state.entries))
        with col2:
            st.metric("Orders", f"£{orders_total:.2f}")
        with col3:
            st.metric("Deliveries", f"£{deliveries_total:.2f}")
        with col4:
            st.metric("Final Total", f"£{final:.2f}")
        
        st.markdown("---")
        
        # Step-by-step calculation
        st.markdown("### Calculation Details")
        
        st.write(f"**Step 1:** Orders £{orders_total:.2f}")
        st.write(f"**Step 2:** + Float £20.00 = £{orders_total + 20.0:.2f}")
        st.write(f"**Step 3:** - Deliveries £{deliveries_total:.2f} = £{orders_total + 20.0 - deliveries_total:.2f}")
        st.write(f"**Step 4:** - Shift £{shift:.2f} = £{orders_total + 20.0 - deliveries_total - shift:.2f}")
        st.write(f"**Step 5:** - Additional £{additional:.2f} = £{orders_total + 20.0 - deliveries_total - shift - additional:.2f}")
        if include_saved:
            st.write(f"**Step 6:** - Saved Online £{saved_online_amount:.2f} = **£{final:.2f}**")
        else:
            st.write(f"**Final:** **£{final:.2f}**")
        
        st.markdown("---")
        
        # Delivery breakdown - stacked on mobile
        st.markdown("### Delivery Breakdown")
        
        st.write("**🌐 Online Deliveries:**")
        ob = breakdown(st.session_state.entries, online=True)
        if ob:
            for charge, count in sorted(ob.items()):
                st.write(f"  £{charge} × {count} = £{float(charge) * count:.2f}")
            st.write(f"**Total:** £{online_total:.2f}")
        else:
            st.write("  No online deliveries")
        
        st.write("**🚗 Other Deliveries:**")
        ob2 = breakdown(st.session_state.entries, online=False)
        if ob2:
            for charge, count in sorted(ob2.items()):
                st.write(f"  £{charge} × {count} = £{float(charge) * count:.2f}")
            st.write(f"**Total:** £{other_total:.2f}")
        else:
            st.write("  No other deliveries")
else:
    st.info("📭 Add entries to cash up.")

# --- History ---
st.header("📜 History")
if data["history"]:
    st.markdown(f"**Total Records:** {len(data['history'])}")
    
    for i, h in enumerate(reversed(data["history"][-10:])):
        hist_idx = len(data["history"]) - 1 - i
        with st.expander(f"📅 {h['date']} — Final: £{h['final']:.2f} | Orders: £{h['orders_total']:.2f}"):
            # Mobile-friendly metric layout - 2 columns
            metric_cols = st.columns(2)
            with metric_cols[0]:
                st.metric("Entries", h.get('entry_count', 0))
                st.metric("Online", f"£{h['online_total']:.2f}")
            with metric_cols[1]:
                st.metric("Deliveries", f"£{h['deliveries_total']:.2f}")
                st.metric("Final", f"£{h['final']:.2f}")
            
            st.markdown(f"**Shift:** £{h['shift']:.2f} | **Additional:** £{h['additional']:.2f}")
            
            if h.get("saved_online_included", False):
                st.info(f"💾 Saved Online Deducted: £{h.get('saved_online_amount',0.0):.2f}")
            
            st.markdown("**Entries:**")
            for e in h["entries"]:
                st.text(
                    f"- {e['time']} | "
                    f"{'—' if e['is_online'] or e['order_value']==0 else f'£{e['order_value']:.2f}'} | "
                    f"£{e['delivery_charge']:.2f} "
                    f"{'(Online)' if e['is_online'] else ''}"
                )
            
            ob = h.get("online_breakdown", {})
            if ob:
                st.markdown("**Online Breakdown:** " + "; ".join([f"£{k}×{v}" for k, v in sorted(ob.items())]))
            ob2 = h.get("other_breakdown", {})
            if ob2:
                st.markdown("**Other Breakdown:** " + "; ".join([f"£{k}×{v}" for k, v in sorted(ob2.items())]))
            
            # Delete buttons - stacked on mobile
            col_del1, col_del2 = st.columns([1, 1])
            with col_del1:
                if st.button(f"🗑️ Delete", key=f"delete_{hist_idx}", use_container_width=True):
                    st.session_state[f"confirm_delete_{hist_idx}"] = True
            
            if st.session_state.get(f"confirm_delete_{hist_idx}", False):
                with col_del2:
                    if st.button(f"✅ Confirm", key=f"confirm_delete_btn_{hist_idx}", use_container_width=True):
                        data["history"].pop(hist_idx)
                        save_data(data)
                        st.success("✅ History entry deleted!")
                        st.session_state[f"confirm_delete_{hist_idx}"] = False
    
    st.markdown("---")
    # --- Delete All History ---
    if st.button("🔥 Delete ALL History", use_container_width=True):
        st.session_state["confirm_delete_all"] = True
    
    if st.session_state.get("confirm_delete_all", False):
        col_confirm1, col_confirm2 = st.columns(2)
        with col_confirm1:
            st.warning("⚠️ This will delete ALL history!")
        with col_confirm2:
            if st.button("✅ Yes, Delete All", use_container_width=True):
                data["history"] = []
                save_data(data)
                st.success("✅ All history cleared!")
                st.session_state["confirm_delete_all"] = False
else:
    st.info("📭 No history yet.")

st.markdown("---")
st.markdown("<p style='text-align: center; color: #888; font-size: 0.9em;'>💵 Inam's Cash-Up App | Streamlit Edition</p>", unsafe_allow_html=True)