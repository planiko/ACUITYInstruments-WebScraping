https://acuityinstruments.com/

1. Use input.csv to add product URLs
2. Add ?currency=gbp to URLs to get the correct price in GBP
3. handle is unique product identifier
4. Use regex to clean product descriptions

do description and tabs separately
check if variants have same price in variant_price
reorder colums
variant_image - add https:, remove not found
variant_price - format as number, devide with 100
inventory_quantity - paste formatted as number
sku - add ACU-
options - replace not found with Title, sort original, sort by options, leave only first option, separate if multiple option names
variant_title - delimit by " / "
title - add ACUITY if it doesn't exist already, remove only title for first option
handle - add acuity- if it doesn't exist already, use old handle for existing products for now

descriptions
------------
remove unnecessary columns, append number to make handle unique, keep only first but make sure other descriptions for variants are same by taking only multi variants products, removing sku and order, and delete duplicate columns
short_description - remove <p><br/></p>, <ul></ul>, <h5(.*?)/h5>, ^[\n]+|[\n]+$
merge Compatibility Listtab and Compatibilitytab to Compatibility
merge Contents:tab and Contentstab to Contents
merge Description:tab, Descriptiontab, Descriptontab to Description
merge Fitment Infotab, Fitment:tab, Fitmenttab to Fitment
remove Install Guide:tab, Install Guides:tab, Install Guidestab, Install Guidetab - after checking they only contain install guides
Kit Contents:tab and Kit Contentstab to Kit Contents
tab column exists when there's problem with shipping / warranty tab, remove it
remove Shipping Infotab and Warranties and Returnstab - after checking they only contain shipping / warranty
for all - remove <p><br/></p>, <ul></ul>, <h3><br/></h3>, <h4><br/></h4>, ^[\n]+|[\n]+$
remove  class="(.*?)",  style="(.*?)",  data-mce-fragment="(.*?)",  data-mce-href="(.*?)",  data-mce-style="(.*?)"
remove \n, <ul></ul>
add tab titles as <h3>What to expect</h3>, <h3>Pedal Location</h3>, <h3>Adjustment Specs</h3>, <h3>Kit Contents</h3>, <h3>Contents</h3>, <h3>Fitment</h3>, <h3>Compatibility</h3>
="<h3>Compatibility</h3>"&F2
merge Install Tips, Bonus Content and other video tabs
delete <strong></strong>
search href in all and replace links to https://rhdperformance.co.uk/
=F2&G2&H2&I2&J2&K2&L2&M2&N2&O2
replace src with images on https://rhdperformance.co.uk/ after upload
