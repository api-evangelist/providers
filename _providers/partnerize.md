---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 151
  human_in_the_loop: 2
  name: Partnerize Agentic Access
  operation_count: 321
  slug: partnerize-agentic-access
  summary_line: 321 operations · 151 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: REST API for brands to manage networks, campaigns, payments, commissions, attribution, and partner relationships across the Partnerize platform.
  name: Partnerize Brands API
  slug: brands-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: 'Note: Attribution is a limited availability BETA feature. Attribution features allow you to control who the transaction is attributed to, based on the the configured rules. To process attribution rule'
  name: Partnerize Attribution API
  slug: partnerize-attribution-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Available Commission API from Partnerize — 1 operation(s) for available commission.
  name: Partnerize Available Commission API
  slug: partnerize-available-commission-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Brand Clicks API from Partnerize — 1 operation(s) for brand clicks.
  name: Partnerize Brand Clicks API
  slug: partnerize-brand-clicks-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Brand Conversions API from Partnerize — 1 operation(s) for brand conversions.
  name: Partnerize Brand Conversions API
  slug: partnerize-brand-conversions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Brand Discovery (v2) API from Partnerize — 2 operation(s) for brand discovery (v2).
  name: Partnerize Brand Discovery (v2) API
  slug: partnerize-brand-discovery-v2-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign Conversions API from Partnerize — 1 operation(s) for campaign conversions.
  name: Partnerize Campaign Conversions API
  slug: partnerize-campaign-conversions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign Extra Fields API from Partnerize — 1 operation(s) for campaign extra fields.
  name: Partnerize Campaign Extra Fields API
  slug: partnerize-campaign-extra-fields-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Campaigns can be grouped together.
  name: Partnerize Campaign Group Campaigns API
  slug: partnerize-campaign-group-campaigns-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign Invitations (v2) API from Partnerize — 3 operation(s) for campaign invitations (v2).
  name: Partnerize Campaign Invitations (v2) API
  slug: partnerize-campaign-invitations-v2-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign References (v1) API from Partnerize — 1 operation(s) for campaign references (v1).
  name: Partnerize Campaign References (v1) API
  slug: partnerize-campaign-references-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign Requests and Invites API from Partnerize — 8 operation(s) for campaign requests and invites.
  name: Partnerize Campaign Requests and Invites API
  slug: partnerize-campaign-requests-and-invites-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign Requests (v2) API from Partnerize — 1 operation(s) for campaign requests (v2).
  name: Partnerize Campaign Requests (v2) API
  slug: partnerize-campaign-requests-v2-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Endpoints for retrieving and management the confirmations of changes existing campaign terms and conditions. <br><br> Each change to a set of campaign terms and conditions are recoreded, these changes
  name: Partnerize Campaign Terms and Conditions Acknowledgments API
  slug: partnerize-campaign-terms-and-conditions-acknowledgments-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign Terms and Conditions API from Partnerize — 3 operation(s) for campaign terms and conditions.
  name: Partnerize Campaign Terms and Conditions API
  slug: partnerize-campaign-terms-and-conditions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: 'Transaction Queries (TQs) allow Partners to raise disputes about conversions with a Brand. There are three types of Transaction Queries: - Untracked: A conversion has not been tracked. - Incorrect Com'
  name: Partnerize Campaign Transaction Queries API
  slug: partnerize-campaign-transaction-queries-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaign v3 API from Partnerize — 2 operation(s) for campaign v3.
  name: Partnerize Campaign v3 API
  slug: partnerize-campaign-v3-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: A Campaign is owned by a Brand and a Brand may have multiple Campaigns. A Campaign represents an entity which the Brand uses to represent something that they wish to allow Partners the chance to promo
  name: Partnerize Campaigns API
  slug: partnerize-campaigns-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Campaigns (v1) API from Partnerize — 1 operation(s) for campaigns (v1).
  name: Partnerize Campaigns (v1) API
  slug: partnerize-campaigns-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Endpoints for analysing click data
  name: Partnerize Clicks API
  slug: partnerize-clicks-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Commission Groups API from Partnerize — 1 operation(s) for commission groups.
  name: Partnerize Commission Groups API
  slug: partnerize-commission-groups-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Commission Groups (v1) API from Partnerize — 1 operation(s) for commission groups (v1).
  name: Partnerize Commission Groups (v1) API
  slug: partnerize-commission-groups-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Commissions
  name: Partnerize Commissions API
  slug: partnerize-commissions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Commissions CSV Download
  name: Partnerize Commissions CSV Download API
  slug: partnerize-commissions-csv-download-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Communication Templates API from Partnerize — 3 operation(s) for communication templates.
  name: Partnerize Communication Templates API
  slug: partnerize-communication-templates-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Communications API from Partnerize — 7 operation(s) for communications.
  name: Partnerize Communications API
  slug: partnerize-communications-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Conversion Metrics API from Partnerize — 1 operation(s) for conversion metrics.
  name: Partnerize Conversion Metrics API
  slug: partnerize-conversion-metrics-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Conversion Types API from Partnerize — 1 operation(s) for conversion types.
  name: Partnerize Conversion Types API
  slug: partnerize-conversion-types-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Endpoints for analysing conversion data
  name: Partnerize Conversions API
  slug: partnerize-conversions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Countries API from Partnerize — 1 operation(s) for countries.
  name: Partnerize Countries API
  slug: partnerize-countries-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: 'A Brand may wish to offer pre-generated _Creative_ so that the Partners can advertise the Brand easily. It is possible to categorise Creative with tags and there are 3 distinct Creative formats: Image'
  name: Partnerize Creatives API
  slug: partnerize-creatives-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Creatives (v1) API from Partnerize — 2 operation(s) for creatives (v1).
  name: Partnerize Creatives (v1) API
  slug: partnerize-creatives-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Currencies API from Partnerize — 1 operation(s) for currencies.
  name: Partnerize Currencies API
  slug: partnerize-currencies-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Currency countries API from Partnerize — 1 operation(s) for currency countries.
  name: Partnerize Currency countries API
  slug: partnerize-currency-countries-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Endpoints for current User
  name: Partnerize Current User API
  slug: partnerize-current-user-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Manage partner specific terms and conditions. You can use this group of endpoints to create custom terms and conditions for certain partners.
  name: Partnerize Custom Terms and Conditions API
  slug: partnerize-custom-terms-and-conditions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Databases API from Partnerize — 2 operation(s) for databases.
  name: Partnerize Databases API
  slug: partnerize-databases-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: A Brand may want to offer a specific Deal to Partners on a specific Campaign. These Deals represent a timed promotion which can be programmatically ingested into the Partner's platform and offered dyn
  name: Partnerize Deals API
  slug: partnerize-deals-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Endpoints dealing with the management of tracking deep link domains
  name: Partnerize Deep link domains API
  slug: partnerize-deep-link-domains-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Devices API from Partnerize — 1 operation(s) for devices.
  name: Partnerize Devices API
  slug: partnerize-devices-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Discovery Settings API from Partnerize — 1 operation(s) for discovery settings.
  name: Partnerize Discovery Settings API
  slug: partnerize-discovery-settings-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Exclusive codes are assigned to a partner. If a partner’s exclusive code is redeemed, the partner wins the sale - even if they don’t contribute any clicks.
  name: Partnerize Exclusive Code API
  slug: partnerize-exclusive-code-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Depending on the query parameters, an export request may need to be processed asynchronously. When that happens a background job will be automatically created, and the API response will describe the j
  name: Partnerize Exports API
  slug: partnerize-exports-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Feeds (v1) API from Partnerize — 1 operation(s) for feeds (v1).
  name: Partnerize Feeds (v1) API
  slug: partnerize-feeds-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Filter Sets API from Partnerize — 1 operation(s) for filter sets.
  name: Partnerize Filter Sets API
  slug: partnerize-filter-sets-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Endpoints for analysing impression data
  name: Partnerize Impressions API
  slug: partnerize-impressions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Define a period leading up to the time of purchase where clicks will be ignored and not attributed with a commission. Helps prevent last-click poaching.
  name: Partnerize In-Cart API
  slug: partnerize-in-cart-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Incidents API from Partnerize — 7 operation(s) for incidents.
  name: Partnerize Incidents API
  slug: partnerize-incidents-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: So that Brands can receive payment for all approved conversion events they have generated across a Brand's Campaigns, the Brand must raise an Invoice and send payment to Partnerize. Once the payment h
  name: Partnerize Invoices API
  slug: partnerize-invoices-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Jobs API from Partnerize — 6 operation(s) for jobs.
  name: Partnerize Jobs API
  slug: partnerize-jobs-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Jobs (v1) API from Partnerize — 1 operation(s) for jobs (v1).
  name: Partnerize Jobs (v1) API
  slug: partnerize-jobs-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Locales API from Partnerize — 1 operation(s) for locales.
  name: Partnerize Locales API
  slug: partnerize-locales-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: 'Based on all tracked events, a real-time cache of currencies and non standard conversion and conversion item attributes are kept for all Campaigns and Partners. This endpoint can be used to determine '
  name: Partnerize Meta Attributes API
  slug: partnerize-meta-attributes-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Meta Fields Endpoints
  name: Partnerize Meta Fields API
  slug: partnerize-meta-fields-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Metrics API from Partnerize — 1 operation(s) for metrics.
  name: Partnerize Metrics API
  slug: partnerize-metrics-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Information about the brands the authenticated partner is associated with
  name: Partnerize My Brands API
  slug: partnerize-my-brands-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: A Brand can view all Partners who are created on their network. This endpoint is not specific to a Campaign, therefore it pools all available Partners who have been created or are able to access their
  name: Partnerize Network Partners API
  slug: partnerize-network-partners-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Network Terms and Conditions Acknowledgments (v3) API from Partnerize — 1 operation(s) for network terms and conditions acknowledgments (v3).
  name: Partnerize Network Terms and Conditions Acknowledgments (v3) API
  slug: partnerize-network-terms-and-conditions-acknowledgments-v3-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Terms and conditions endpoint that returns terms and conditions that must be accepted by a partner to join the network.
  name: Partnerize Network Terms and Conditions API
  slug: partnerize-network-terms-and-conditions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Network Terms and Conditions (v3) API from Partnerize — 1 operation(s) for network terms and conditions (v3).
  name: Partnerize Network Terms and Conditions (v3) API
  slug: partnerize-network-terms-and-conditions-v3-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: All API calls are contextual to the User that is making the request, and all User accounts are associated with the Network that they are created on. Each network has a unique `application_user_key`.
  name: Partnerize Networks API
  slug: partnerize-networks-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Paid Search Violations API from Partnerize — 2 operation(s) for paid search violations.
  name: Partnerize Paid Search Violations API
  slug: partnerize-paid-search-violations-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: 'Before Partners can generate conversions for a Campaign, they must be approved to do so. A Partner can apply to be part of a Campaign, or the Brand can choose to add the Partner(s) of their choice to '
  name: Partnerize Participating Partners API
  slug: partnerize-participating-partners-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Participations API from Partnerize — 1 operation(s) for participations.
  name: Partnerize Participations API
  slug: partnerize-participations-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Partner Clicks API from Partnerize — 1 operation(s) for partner clicks.
  name: Partnerize Partner Clicks API
  slug: partnerize-partner-clicks-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Partner Commissions Endpoints
  name: Partnerize Partner Commissions API
  slug: partnerize-partner-commissions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Partner Conversions API from Partnerize — 1 operation(s) for partner conversions.
  name: Partnerize Partner Conversions API
  slug: partnerize-partner-conversions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Partner Details API from Partnerize — 1 operation(s) for partner details.
  name: Partnerize Partner Details API
  slug: partnerize-partner-details-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: A Campaign owner can organise Partners into Partner Groups, also known as Commission Groups. These Groups can be used for Reporting purposes, Commission offers and Voucher Code allocation.
  name: Partnerize Partner Groups API
  slug: partnerize-partner-groups-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Partner Payable API from Partnerize — 1 operation(s) for partner payable.
  name: Partnerize Partner Payable API
  slug: partnerize-partner-payable-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Partner Whitelisting API from Partnerize — 1 operation(s) for partner whitelisting.
  name: Partnerize Partner Whitelisting API
  slug: partnerize-partner-whitelisting-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Partnerize Tag features are what power the Partnerize Tag, delivering Partnerize functionality to websites through the Partnerize Tag. <br><br> Partnerize Tag Features come in all shapes and sizes dep
  name: Partnerize Tag Features API
  slug: partnerize-partnerize-tag-features-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: 'Partnerize Tags allow the creation, management and automated serving of various Partnerize features into websites. <br><br> All generated Partnerize Tags include a `url` of which can be embedded into '
  name: Partnerize Tags API
  slug: partnerize-partnerize-tags-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Partnership Models API from Partnerize — 1 operation(s) for partnership models.
  name: Partnerize Partnership Models API
  slug: partnerize-partnership-models-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Payment Details API from Partnerize — 1 operation(s) for payment details.
  name: Partnerize Payment Details API
  slug: partnerize-payment-details-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Placeholders API from Partnerize — 1 operation(s) for placeholders.
  name: Partnerize Placeholders API
  slug: partnerize-placeholders-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Platform Communications API from Partnerize — 5 operation(s) for platform communications.
  name: Partnerize Platform Communications API
  slug: partnerize-platform-communications-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Campaigns can have one preferred partner at any time. A sale will be attributed to a preferred partner if they contribute any clicks to that sale.
  name: Partnerize Preferred Partner API
  slug: partnerize-preferred-partner-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: A Brand may want to offer a selection of Product Feeds to their Partners on a specific Campaign. When a Product Feed is created, it will be periodically downloaded and parsed for all Partners who part
  name: Partnerize Product Feeds API
  slug: partnerize-product-feeds-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Promotional Commission Endpoints
  name: Partnerize Promotional Commissions API
  slug: partnerize-promotional-commissions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Promotional Methods API from Partnerize — 1 operation(s) for promotional methods.
  name: Partnerize Promotional Methods API
  slug: partnerize-promotional-methods-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Partner management endpoints
  name: Partnerize Publishers API
  slug: partnerize-publishers-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Reporting Meta is functionality that allows Brands to generate reports based on specific meta data.
  name: Partnerize Reporting on Meta data API
  slug: partnerize-reporting-on-meta-data-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Manage sets of filters for reporting. Those can be saved for either a single campaign or a campaign group.
  name: Partnerize Saved Reports API
  slug: partnerize-saved-reports-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Once funds have been received from the Brand, Partnerize will allocate all Commissions to the relevant Partners.
  name: Partnerize Self-billing API
  slug: partnerize-self-billing-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Split all CPA commissions between the initiator (first click), contributors (supporting click) and convertor (last click) in the click chain.
  name: Partnerize Split API
  slug: partnerize-split-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Summary API from Partnerize — 1 operation(s) for summary.
  name: Partnerize Summary API
  slug: partnerize-summary-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Suppressed codes are assigned to a campaign. If a suppressed code is matched, the sale is no longer rewarded - even if there are supporting clicks.
  name: Partnerize Suppressed Code API
  slug: partnerize-suppressed-code-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Terms and Conditions API from Partnerize — 2 operation(s) for terms and conditions.
  name: Partnerize Terms and Conditions API
  slug: partnerize-terms-and-conditions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Tiered Commissions API from Partnerize — 1 operation(s) for tiered commissions.
  name: Partnerize Tiered Commissions API
  slug: partnerize-tiered-commissions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Commission Tiers Endpoints
  name: Partnerize Tiers API
  slug: partnerize-tiers-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Timezones API from Partnerize — 1 operation(s) for timezones.
  name: Partnerize Timezones API
  slug: partnerize-timezones-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Tracking Links API from Partnerize — 2 operation(s) for tracking links.
  name: Partnerize Tracking Links API
  slug: partnerize-tracking-links-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Traffic Sources API from Partnerize — 1 operation(s) for traffic sources.
  name: Partnerize Traffic Sources API
  slug: partnerize-traffic-sources-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Transaction Queries API from Partnerize — 3 operation(s) for transaction queries.
  name: Partnerize Transaction Queries API
  slug: partnerize-transaction-queries-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Transaction Query Reasons API from Partnerize — 2 operation(s) for transaction query reasons.
  name: Partnerize Transaction Query Reasons API
  slug: partnerize-transaction-query-reasons-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The US States API from Partnerize — 1 operation(s) for us states.
  name: Partnerize US States API
  slug: partnerize-us-states-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The User Contexts API from Partnerize — 1 operation(s) for user contexts.
  name: Partnerize User Contexts API
  slug: partnerize-user-contexts-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Verticals API from Partnerize — 1 operation(s) for verticals.
  name: Partnerize Verticals API
  slug: partnerize-verticals-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: A Voucher references a coupon code, or voucher code which the Brand offers to their customers to usually perform a price discount at the end of the transaction. Specific rules can be set to defined Vo
  name: Partnerize Voucher Codes API
  slug: partnerize-voucher-codes-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Voucher Codes (v1) API from Partnerize — 1 operation(s) for voucher codes (v1).
  name: Partnerize Voucher Codes (v1) API
  slug: partnerize-voucher-codes-v1-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: Voucher Commission Endpoints
  name: Partnerize Voucher Commissions API
  slug: partnerize-voucher-commissions-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Website Types API from Partnerize — 1 operation(s) for website types.
  name: Partnerize Website Types API
  slug: partnerize-website-types-api
- baseURL: https://api.partnerize.com
  baseurl_source: declared
  description: The Websites API from Partnerize — 2 operation(s) for websites.
  name: Partnerize Websites API
  slug: partnerize-websites-api
artifact_total: 223
collections:
- collection_type: open
  name: Partnerize Brands Attribution API
  slug: open-partnerize-attribution-api
- collection_type: open
  name: Partnerize Brands Attribution Available Commission API
  slug: open-partnerize-available-commission-api
- collection_type: open
  name: Partnerize Brands Attribution Brand Clicks API
  slug: open-partnerize-brand-clicks-api
- collection_type: open
  name: Partnerize Brands Attribution Brand Conversions API
  slug: open-partnerize-brand-conversions-api
- collection_type: open
  name: Partnerize Brands Attribution Brand Discovery (v2) API
  slug: open-partnerize-brand-discovery-v2-api
- collection_type: open
  name: Partnerize Attribution Brands API
  slug: open-partnerize-brands-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Conversions API
  slug: open-partnerize-campaign-conversions-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Extra Fields API
  slug: open-partnerize-campaign-extra-fields-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Group Campaigns API
  slug: open-partnerize-campaign-group-campaigns-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Invitations (v2) API
  slug: open-partnerize-campaign-invitations-v2-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign References (v1) API
  slug: open-partnerize-campaign-references-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Requests and Invites API
  slug: open-partnerize-campaign-requests-and-invites-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Requests (v2) API
  slug: open-partnerize-campaign-requests-v2-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Terms and Conditions Acknowledgments API
  slug: open-partnerize-campaign-terms-and-conditions-acknowledgments-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Terms and Conditions API
  slug: open-partnerize-campaign-terms-and-conditions-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign Transaction Queries API
  slug: open-partnerize-campaign-transaction-queries-api
- collection_type: open
  name: Partnerize Brands Attribution Campaign v3 API
  slug: open-partnerize-campaign-v3-api
- collection_type: open
  name: Partnerize Brands Attribution Campaigns API
  slug: open-partnerize-campaigns-api
- collection_type: open
  name: Partnerize Brands Attribution Campaigns (v1) API
  slug: open-partnerize-campaigns-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Clicks API
  slug: open-partnerize-clicks-api
- collection_type: open
  name: Partnerize Brands Attribution Commission Groups API
  slug: open-partnerize-commission-groups-api
- collection_type: open
  name: Partnerize Brands Attribution Commission Groups (v1) API
  slug: open-partnerize-commission-groups-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Commissions API
  slug: open-partnerize-commissions-api
- collection_type: open
  name: Partnerize Brands Attribution Commissions CSV Download API
  slug: open-partnerize-commissions-csv-download-api
- collection_type: open
  name: Partnerize Brands Attribution Communication Templates API
  slug: open-partnerize-communication-templates-api
- collection_type: open
  name: Partnerize Brands Attribution Communications API
  slug: open-partnerize-communications-api
- collection_type: open
  name: Partnerize Brands Attribution Conversion Metrics API
  slug: open-partnerize-conversion-metrics-api
- collection_type: open
  name: Partnerize Brands Attribution Conversion Types API
  slug: open-partnerize-conversion-types-api
- collection_type: open
  name: Partnerize Brands Attribution Conversions API
  slug: open-partnerize-conversions-api
- collection_type: open
  name: Partnerize Brands Attribution Countries API
  slug: open-partnerize-countries-api
- collection_type: open
  name: Partnerize Brands Attribution Creatives API
  slug: open-partnerize-creatives-api
- collection_type: open
  name: Partnerize Brands Attribution Creatives (v1) API
  slug: open-partnerize-creatives-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Currencies API
  slug: open-partnerize-currencies-api
- collection_type: open
  name: Partnerize Brands Attribution Currency countries API
  slug: open-partnerize-currency-countries-api
- collection_type: open
  name: Partnerize Brands Attribution Current User API
  slug: open-partnerize-current-user-api
- collection_type: open
  name: Partnerize Brands Attribution Custom Terms and Conditions API
  slug: open-partnerize-custom-terms-and-conditions-api
- collection_type: open
  name: Partnerize Brands Attribution Databases API
  slug: open-partnerize-databases-api
- collection_type: open
  name: Partnerize Brands Attribution Deals API
  slug: open-partnerize-deals-api
- collection_type: open
  name: Partnerize Brands Attribution Deep link domains API
  slug: open-partnerize-deep-link-domains-api
- collection_type: open
  name: Partnerize Brands Attribution Devices API
  slug: open-partnerize-devices-api
- collection_type: open
  name: Partnerize Brands Attribution Discovery Settings API
  slug: open-partnerize-discovery-settings-api
- collection_type: open
  name: Partnerize Brands Attribution Exclusive Code API
  slug: open-partnerize-exclusive-code-api
- collection_type: open
  name: Partnerize Brands Attribution Exports API
  slug: open-partnerize-exports-api
- collection_type: open
  name: Partnerize Brands Attribution Feeds (v1) API
  slug: open-partnerize-feeds-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Filter Sets API
  slug: open-partnerize-filter-sets-api
- collection_type: open
  name: Partnerize Brands Attribution Impressions API
  slug: open-partnerize-impressions-api
- collection_type: open
  name: Partnerize Brands Attribution In-Cart API
  slug: open-partnerize-in-cart-api
- collection_type: open
  name: Partnerize Brands Attribution Incidents API
  slug: open-partnerize-incidents-api
- collection_type: open
  name: Partnerize Brands Attribution Invoices API
  slug: open-partnerize-invoices-api
- collection_type: open
  name: Partnerize Brands Attribution Jobs API
  slug: open-partnerize-jobs-api
- collection_type: open
  name: Partnerize Brands Attribution Jobs (v1) API
  slug: open-partnerize-jobs-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Locales API
  slug: open-partnerize-locales-api
- collection_type: open
  name: Partnerize Brands Attribution Meta Attributes API
  slug: open-partnerize-meta-attributes-api
- collection_type: open
  name: Partnerize Brands Attribution Meta Fields API
  slug: open-partnerize-meta-fields-api
- collection_type: open
  name: Partnerize Brands Attribution Metrics API
  slug: open-partnerize-metrics-api
- collection_type: open
  name: Partnerize Brands Attribution My Brands API
  slug: open-partnerize-my-brands-api
- collection_type: open
  name: Partnerize Brands Attribution Network Partners API
  slug: open-partnerize-network-partners-api
- collection_type: open
  name: Partnerize Brands Attribution Network Terms and Conditions Acknowledgments (v3) API
  slug: open-partnerize-network-terms-and-conditions-acknowledgments-v3-api
- collection_type: open
  name: Partnerize Brands Attribution Network Terms and Conditions API
  slug: open-partnerize-network-terms-and-conditions-api
- collection_type: open
  name: Partnerize Brands Attribution Network Terms and Conditions (v3) API
  slug: open-partnerize-network-terms-and-conditions-v3-api
- collection_type: open
  name: Partnerize Brands Attribution Networks API
  slug: open-partnerize-networks-api
- collection_type: open
  name: Partnerize Brands Attribution Paid Search Violations API
  slug: open-partnerize-paid-search-violations-api
- collection_type: open
  name: Partnerize Brands Attribution Participating Partners API
  slug: open-partnerize-participating-partners-api
- collection_type: open
  name: Partnerize Brands Attribution Participations API
  slug: open-partnerize-participations-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Clicks API
  slug: open-partnerize-partner-clicks-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Commissions API
  slug: open-partnerize-partner-commissions-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Conversions API
  slug: open-partnerize-partner-conversions-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Details API
  slug: open-partnerize-partner-details-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Groups API
  slug: open-partnerize-partner-groups-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Payable API
  slug: open-partnerize-partner-payable-api
- collection_type: open
  name: Partnerize Brands Attribution Partner Whitelisting API
  slug: open-partnerize-partner-whitelisting-api
- collection_type: open
  name: Partnerize Brands Attribution Partnerize Tag Features API
  slug: open-partnerize-partnerize-tag-features-api
- collection_type: open
  name: Partnerize Brands Attribution Partnerize Tags API
  slug: open-partnerize-partnerize-tags-api
- collection_type: open
  name: Partnerize Brands Attribution Partnership Models API
  slug: open-partnerize-partnership-models-api
- collection_type: open
  name: Partnerize Brands Attribution Payment Details API
  slug: open-partnerize-payment-details-api
- collection_type: open
  name: Partnerize Brands Attribution Placeholders API
  slug: open-partnerize-placeholders-api
- collection_type: open
  name: Partnerize Brands Attribution Platform Communications API
  slug: open-partnerize-platform-communications-api
- collection_type: open
  name: Partnerize Brands Attribution Preferred Partner API
  slug: open-partnerize-preferred-partner-api
- collection_type: open
  name: Partnerize Brands Attribution Product Feeds API
  slug: open-partnerize-product-feeds-api
- collection_type: open
  name: Partnerize Brands Attribution Promotional Commissions API
  slug: open-partnerize-promotional-commissions-api
- collection_type: open
  name: Partnerize Brands Attribution Promotional Methods API
  slug: open-partnerize-promotional-methods-api
- collection_type: open
  name: Partnerize Brands Attribution Publishers API
  slug: open-partnerize-publishers-api
- collection_type: open
  name: Partnerize Brands Attribution Reporting on Meta data API
  slug: open-partnerize-reporting-on-meta-data-api
- collection_type: open
  name: Partnerize Brands Attribution Saved Reports API
  slug: open-partnerize-saved-reports-api
- collection_type: open
  name: Partnerize Brands Attribution Self-billing API
  slug: open-partnerize-self-billing-api
- collection_type: open
  name: Partnerize Brands Attribution Split API
  slug: open-partnerize-split-api
- collection_type: open
  name: Partnerize Brands Attribution Summary API
  slug: open-partnerize-summary-api
- collection_type: open
  name: Partnerize Brands Attribution Suppressed Code API
  slug: open-partnerize-suppressed-code-api
- collection_type: open
  name: Partnerize Brands Attribution Terms and Conditions API
  slug: open-partnerize-terms-and-conditions-api
- collection_type: open
  name: Partnerize Brands Attribution Tiered Commissions API
  slug: open-partnerize-tiered-commissions-api
- collection_type: open
  name: Partnerize Brands Attribution Tiers API
  slug: open-partnerize-tiers-api
- collection_type: open
  name: Partnerize Brands Attribution Timezones API
  slug: open-partnerize-timezones-api
- collection_type: open
  name: Partnerize Brands Attribution Tracking Links API
  slug: open-partnerize-tracking-links-api
- collection_type: open
  name: Partnerize Brands Attribution Traffic Sources API
  slug: open-partnerize-traffic-sources-api
- collection_type: open
  name: Partnerize Brands Attribution Transaction Queries API
  slug: open-partnerize-transaction-queries-api
- collection_type: open
  name: Partnerize Brands Attribution Transaction Query Reasons API
  slug: open-partnerize-transaction-query-reasons-api
- collection_type: open
  name: Partnerize Brands Attribution US States API
  slug: open-partnerize-us-states-api
- collection_type: open
  name: Partnerize Brands Attribution User Contexts API
  slug: open-partnerize-user-contexts-api
- collection_type: open
  name: Partnerize Brands Attribution Verticals API
  slug: open-partnerize-verticals-api
- collection_type: open
  name: Partnerize Brands Attribution Voucher Codes API
  slug: open-partnerize-voucher-codes-api
- collection_type: open
  name: Partnerize Brands Attribution Voucher Codes (v1) API
  slug: open-partnerize-voucher-codes-v1-api
- collection_type: open
  name: Partnerize Brands Attribution Voucher Commissions API
  slug: open-partnerize-voucher-commissions-api
- collection_type: open
  name: Partnerize Brands Attribution Website Types API
  slug: open-partnerize-website-types-api
- collection_type: open
  name: Partnerize Brands Attribution Websites API
  slug: open-partnerize-websites-api
common:
- group: other
  href: https://artifacts.apis.io/partnerize/capabilities/partnerize-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/partnerize-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/partnerize/agentic-access/partnerize-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/partnerize-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/partnerize/security/partnerize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partnerize-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://partnerize.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.partnerize.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/performancehorizongroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/partnerize
- group: company
  title: ''
  type: Blog
  url: https://partnerize.com/resources/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://partnerize.com/feed
- group: design
  href: https://artifacts.apis.io/partnerize/vocabulary/partnerize-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/partnerize-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/partnerize/json-ld/partnerize-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/partnerize-context.jsonld
- group: build
  href: https://artifacts.apis.io/partnerize/examples/partnerize-examples.json
  title: ''
  type: Examples
  url: examples/partnerize-examples.json
- group: commercial
  title: ''
  type: Pricing
  url: https://partnerize.com/pricing
- group: other
  title: ''
  type: X
  url: https://twitter.com/partnerize
- group: commercial
  href: https://artifacts.apis.io/partnerize/plans/partnerize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/partnerize-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/partnerize/rate-limits/partnerize-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/partnerize-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/partnerize/finops/partnerize-finops.yml
  title: ''
  type: FinOps
  url: finops/partnerize-finops.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.partnerize.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.partnerize.com/brand/
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.partnerize.com/brand/#section/Quick-Start
- group: operate
  title: ''
  type: Support
  url: https://partnerize.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://signup.partnerize.com/signup/en
- group: start
  title: ''
  type: Login
  url: https://console.partnerize.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://partnerize.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partnerize.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/performancehorizongroup
- group: build
  href: https://artifacts.apis.io/partnerize/packages/partnerize-packages.yml
  title: ''
  type: Packages
  url: packages/partnerize-packages.yml
- group: build
  href: https://artifacts.apis.io/partnerize/packages/partnerize-packages.yml
  title: ''
  type: SDKs
  url: packages/partnerize-packages.yml
- group: agent
  href: https://artifacts.apis.io/partnerize/llms/partnerize-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/partnerize-llms.txt
- group: auth
  href: https://artifacts.apis.io/partnerize/authentication/partnerize-authentication.yml
  title: ''
  type: Authentication
  url: authentication/partnerize-authentication.yml
- group: design
  href: https://artifacts.apis.io/partnerize/conventions/partnerize-conventions.yml
  title: ''
  type: Conventions
  url: conventions/partnerize-conventions.yml
- group: design
  href: https://artifacts.apis.io/partnerize/errors/partnerize-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/partnerize-problem-types.yml
- group: design
  href: https://artifacts.apis.io/partnerize/errors/partnerize-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/partnerize-error-codes.yml
- group: design
  href: https://artifacts.apis.io/partnerize/lifecycle/partnerize-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/partnerize-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://api-docs.partnerize.com/brand/#section/API-Change-Management-Policy
- group: operate
  href: https://artifacts.apis.io/partnerize/changelog/partnerize-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/partnerize-changelog.yml
- group: design
  href: https://artifacts.apis.io/partnerize/conformance/partnerize-conformance.yml
  title: ''
  type: Conformance
  url: conformance/partnerize-conformance.yml
- group: design
  href: https://artifacts.apis.io/partnerize/data-model/partnerize-data-model.yml
  title: ''
  type: DataModel
  url: data-model/partnerize-data-model.yml
- group: agent
  href: https://artifacts.apis.io/partnerize/mcp/partnerize-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/partnerize-mcp.yml
- group: agent
  href: https://artifacts.apis.io/partnerize/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/partnerize/terms/partnerize-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/partnerize-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/partnerize/privacy/partnerize-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/partnerize-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/partnerize/deprecation/partnerize-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/partnerize-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/partnerize/eligibility/partnerize-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/partnerize-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/partnerize/data-license/partnerize-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/partnerize-data-license.yml
created: '2026-06-13'
description: Partnerize is a partnership-automation platform for affiliate, influencer and performance marketing, used by brands to discover and recruit partners, track clicks and conversions, calculate and pay commissions, guard against fraud, and report on channel performance. Its API is built API-first — the Partnerize console runs on top of it — and is published as two OpenAPI documents, a Brands API and a Partners API, covering 327 operations across three concurrent versions (v1, v2 and v3) on api.partnerize.com, authenticated with HTTP Basic over an application key and a user API key.
examples:
- key_count: 3
  name: Partnerize Examples
  slug: partnerize-examples
finops:
- has_sources: true
  method: derived
  name: Partnerize Finops
  primary_unit: ''
  service_category: ''
  slug: partnerize-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/partnerize.png
json_schemas:
- name: Partnerize Brands API Schemas
  property_count: 0
  slug: partnerize-brands-api
- name: Partnerize Partners API Schemas
  property_count: 0
  slug: partnerize-partners-api
jsonld:
- class_count: 396
  name: Partnerize Context
  property_count: 4
  slug: partnerize-context
layout: provider
modified: '2026-09-16'
name: Partnerize
nav: Providers
network: true
overview: 'Partnerize publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 104 APIs, including Brands API, Attribution API, Available Commission API, and 101 more. Tagged areas include Affiliate Marketing, Partner Marketing, Partnerships, Performance Marketing, and Commissions.


  The Partnerize catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Partnerize''s developer surface includes documentation, engineering blog, code examples, pricing, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: Partnerize Plans Pricing
  plan_count: 0
  slug: partnerize-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Partnerize Rate Limits
  slug: partnerize-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Partnerize — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: partnerize-jsonschema-spectral-rules
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.73
  coverage:
    artifact_dirs: 41
    catalog_earned: 66.2
    catalog_earned_first_party: 8.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 48.9
    contract_governance: 28.0
    contract_quality: 64.2
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 56.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 104
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/partnerize/partnerize-2026-06-20T191430.png
security:
- kind: authentication
  name: Partnerize Authentication
  slug: partnerize-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Partnerize Domain Security
  slug: partnerize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Submit bulk conversions to Partnerize and monitor the job
  slug: partnerize-bulk-conversions-and-jobs
- name: Review Partnerize commissions and reconcile partner payables
  slug: partnerize-commission-and-payables-review
- name: Recruit and onboard a partner onto a Partnerize campaign
  slug: partnerize-onboard-partner-to-campaign
- name: Report on partner performance in a Partnerize campaign
  slug: partnerize-partner-performance-report
slug: partnerize
tags:
- Affiliate Marketing
- Partner Marketing
- Partnerships
- Performance Marketing
- Commissions
- Tracking
- Analytics
website: https://partnerize.com
---
