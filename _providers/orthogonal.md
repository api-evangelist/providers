---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: Credit balance, usage, and transaction history.
  name: Orthogonal Account API
  phrasing_intents:
  - id: getBalance
    intent: Check my credit balance
    question: How much credit do I have left on my Orthogonal account?
  - id: listTransactions
    intent: View my credit transaction history
    question: Where can I see the history of credit transactions on my account?
  - id: getUsage
    intent: View my API usage history
    question: How much have I used the API so far?
  phrasing_ops: 3
  slug: orthogonal-account-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: Find APIs and endpoints, inspect parameters, and get code snippets.
  name: Orthogonal Discovery API
  phrasing_intents:
  - id: searchApis
    intent: Search the API catalog by natural language
    question: How do I find the right API for a given task by describing it in plain language?
  - id: getDetails
    intent: Get full parameter details for an endpoint
    question: What parameters does a specific API endpoint expect?
  - id: integrate
    intent: Get ready-to-use code snippets for an endpoint
    question: Can I get code snippets that I can drop straight into my app for an endpoint?
  - id: listEndpoints
    intent: List all available APIs and endpoints
    question: Which APIs and endpoints are available to integrate with?
  phrasing_ops: 4
  slug: orthogonal-discovery-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: Execute a call against any catalog API through Orthogonal.
  name: Orthogonal Run API
  phrasing_intents:
  - id: runApi
    intent: Call an external API through Orthogonal
    question: How do I call a third-party API like Stripe or OpenAI through Orthogonal?
  phrasing_ops: 1
  slug: orthogonal-run-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Abstract Avatars API from Orthogonal — 1 operation(s) for abstract avatars.
  name: Orthogonal Abstract Avatars API
  phrasing_intents:
  - id: avatars_GET__v1
    intent: Generate an abstract avatar from a name
    question: How do I get a stylized avatar image from a person's name?
  phrasing_ops: 1
  slug: orthogonal-abstract-avatars-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Abstract Company Enrichment API from Orthogonal — 1 operation(s) for abstract company enrichment.
  name: Orthogonal Abstract Company Enrichment API
  phrasing_intents:
  - id: company_enrichment_GET__v2
    intent: Get company information from a domain
    question: Can I get a company's name, logo and headcount from its domain?
  phrasing_ops: 1
  slug: orthogonal-abstract-company-enrichment-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Abstract Email Reputation API from Orthogonal — 1 operation(s) for abstract email reputation.
  name: Orthogonal Abstract Email Reputation API
  phrasing_intents:
  - id: email_reputation_GET__v1
    intent: Get deliverability reputation for an email
    question: Is this email address likely to bounce or land in spam?
  phrasing_ops: 1
  slug: orthogonal-abstract-email-reputation-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Abstract Exchange Rates API from Orthogonal — 3 operation(s) for abstract exchange rates.
  name: Orthogonal Abstract Exchange Rates API
  phrasing_intents:
  - id: exchange_rates_GET__v1_convert
    intent: Convert an amount between currencies
    question: How do I convert dollars into euros at today's rate?
  - id: exchange_rates_GET__v1_historical
    intent: Get exchange rates for a past date
    question: What were the exchange rates on a specific day last month?
  - id: exchange_rates_GET__v1_live
    intent: Get the latest exchange rates for a base currency
    question: What are the current exchange rates for USD?
  phrasing_ops: 3
  slug: orthogonal-abstract-exchange-rates-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Abstract IBAN Validation API from Orthogonal — 1 operation(s) for abstract iban validation.
  name: Orthogonal Abstract IBAN Validation API
  phrasing_intents:
  - id: iban_validation_GET__v1
    intent: Validate an IBAN and get bank details
    question: Is this IBAN valid and what bank and country does it belong to?
  phrasing_ops: 1
  slug: orthogonal-abstract-iban-validation-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Abstract IP Intelligence API from Orthogonal — 1 operation(s) for abstract ip intelligence.
  name: Orthogonal Abstract IP Intelligence API
  phrasing_intents:
  - id: ip_intelligence_GET__v1
    intent: Get geolocation and security intelligence for an IP
    question: Is this IP address a VPN, proxy or Tor exit node?
  phrasing_ops: 1
  slug: orthogonal-abstract-ip-intelligence-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Abstract Phone Intelligence API from Orthogonal — 1 operation(s) for abstract phone intelligence.
  name: Orthogonal Abstract Phone Intelligence API
  phrasing_intents:
  - id: phone_intelligence_GET__v1
    intent: Get carrier and line type intelligence for a phone number
    question: Which carrier and line type does a phone number belong to?
  phrasing_ops: 1
  slug: orthogonal-abstract-phone-intelligence-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Abstract Timezone API from Orthogonal — 2 operation(s) for abstract timezone.
  name: Orthogonal Abstract Timezone API
  phrasing_intents:
  - id: timezone_GET__v1_convert_time
    intent: Convert a time between two timezones
    question: How do I convert a time from London to Tokyo?
  - id: timezone_GET__v1_current_time
    intent: Get the current time and timezone for a location
    question: What time is it right now in Tokyo?
  phrasing_ops: 2
  slug: orthogonal-abstract-timezone-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Abstract VAT Validation API from Orthogonal — 3 operation(s) for abstract vat validation.
  name: Orthogonal Abstract VAT Validation API
  phrasing_intents:
  - id: vat_validation_GET__v1_validate
    intent: Validate a VAT number and get company details
    question: Is this company's VAT number valid?
  - id: vat_validation_GET__v1_calculate
    intent: Calculate VAT for a price and country
    question: How much VAT do I owe on a sale in a given country?
  - id: vat_validation_GET__v1_categories
    intent: List VAT rate categories for a country
    question: What VAT categories exist for a country?
  phrasing_ops: 3
  slug: orthogonal-abstract-vat-validation-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The AgentMail API from Orthogonal — 14 operation(s) for agentmail.
  name: Orthogonal Agent Mail API
  phrasing_intents:
  - id: agentmail_GET__v0_inboxes_inbox_id_drafts_draft_id_
    intent: Get a draft's full content
    question: How do I see the full content and attachments of a draft?
  - id: agentmail_DELETE__v0_inboxes_inbox_id_drafts_draft_id_
    intent: Delete a draft
    question: Can I permanently delete a draft I saved?
  - id: agentmail_PATCH__v0_inboxes_inbox_id_drafts_draft_id_
    intent: Update an existing draft
    question: Can I edit a draft I already saved?
  - id: agentmail_POST__v0_inboxes_inbox_id_drafts_draft_id_send
    intent: Send a saved draft
    question: How do I send a draft I saved as an email?
  - id: agentmail_GET__v0_inboxes_inbox_id_
    intent: Get an inbox's details
    question: What display name and creation date does an inbox have?
  - id: agentmail_PATCH__v0_inboxes_inbox_id_
    intent: Rename an inbox or change its client ID
    question: Can I rename an inbox?
  - id: agentmail_DELETE__v0_inboxes_inbox_id_
    intent: Delete an inbox and its contents
    question: Can I permanently delete an inbox and everything in it?
  - id: agentmail_GET__v0_inboxes_inbox_id_threads_thread_id_
    intent: Get a thread and its messages
    question: How do I read every message in a thread?
  phrasing_ops: 21
  slug: orthogonal-agentmail-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The AgentPhone API from Orthogonal — 17 operation(s) for agentphone.
  name: Orthogonal Agent Phone API
  phrasing_intents:
  - id: agentphone_POST__v0_agent_verify
    intent: Verify an agent's OTP code
    question: How do I confirm the one-time code an agent sent me?
  - id: agentphone_PATCH__v1_agents_agentId_
    intent: Update an agent's fields
    question: Can I change an agent's name or prompt without recreating it?
  - id: agentphone_DELETE__v1_agents_agentId_
    intent: Permanently delete an agent
    question: How do I permanently remove an agent I no longer need?
  - id: agentphone_GET__v1_agents_agentId_
    intent: Get an agent's details
    question: What name, voice and prompt does a specific agent have?
  - id: agentphone_DELETE__v1_agents_agentId_numbers_numberId_
    intent: Detach a phone number from an agent
    question: How do I take a phone number off an agent without releasing it?
  - id: agentphone_GET__v1_agents_voices
    intent: List available agent voices
    question: Which voice providers and voices are available for agents?
  - id: agentphone_POST__v1_agents_agentId_webhook
    intent: Set an agent's webhook URL
    question: How do I point an agent's webhook to my own endpoint?
  - id: agentphone_GET__v1_agents_agentId_webhook
    intent: Get an agent's webhook URL
    question: Where is the webhook URL for a specific agent?
  phrasing_ops: 20
  slug: orthogonal-agentphone-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Andi Search API API from Orthogonal — 1 operation(s) for andi search api.
  name: Orthogonal Andi Search API
  phrasing_intents:
  - id: andi_GET__v1_search
    intent: Search the Andi API marketplace
    question: Can I find APIs in the Andi marketplace by keyword?
  phrasing_ops: 1
  slug: orthogonal-andi-search-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Apollo API API from Orthogonal — 9 operation(s) for apollo api.
  name: Orthogonal Apollo API
  phrasing_intents:
  - id: apollo_POST__api_v1_organizations_bulk_enrich
    intent: Enrich up to 10 companies in one request
    question: Can I enrich a batch of companies in a single call?
  - id: apollo_POST__api_v1_news_articles_search
    intent: Search news articles about a company
    question: What news is coming out about a company?
  - id: apollo_POST__api_v1_people_match
    intent: Enrich a person by email or name
    question: Can I find a person's profile from just their email?
  - id: apollo_GET__api_v1_organizations_id_
    intent: Get a company's full profile
    question: What complete profile does Apollo hold for a company?
  - id: apollo_POST__api_v1_people_bulk_match
    intent: Enrich up to 10 people in one request
    question: Can I enrich a batch of people in a single call?
  - id: apollo_POST__api_v1_mixed_companies_search
    intent: Search companies in the Apollo database
    question: Can I search the Apollo database for companies by filters?
  - id: apollo_GET__api_v1_organizations_enrich
    intent: Enrich a company by domain
    question: Can I enrich a company using just its website domain?
  - id: apollo_GET__api_v1_organizations_organization_id_job_postings
    intent: Get a company's job postings
    question: What jobs are currently open at a company?
  phrasing_ops: 9
  slug: orthogonal-apollo-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Aviato API from Orthogonal — 25 operation(s) for aviato.
  name: Orthogonal Aviato API
  phrasing_intents:
  - id: aviato_GET__social_post_postUrn_reactions
    intent: Get reactions on a LinkedIn post
    question: How many likes and reactions has a particular LinkedIn post received?
  - id: aviato_GET__social_post_postUrn_reshares
    intent: Get reshares of a LinkedIn post
    question: How many times has a LinkedIn post been reshared?
  - id: aviato_GET__person_vestings
    intent: Get a person's stock vestings
    question: Which stock options or vestings does a person hold?
  - id: aviato_GET__person_simple_search
    intent: Search people with simple query parameters
    question: Can I search people with a simple query instead of the full Aviato DSL?
  - id: aviato_GET__company_funds
    intent: Get a company's raised funds
    question: How much money has a company raised in total?
  - id: aviato_GET__company_funding_rounds
    intent: Get a company's funding rounds
    question: What funding rounds has a company gone through?
  - id: aviato_GET__person_email
    intent: Get a person's email addresses
    question: What email addresses are on file for a person?
  - id: aviato_GET__social_post_postUrn_comments
    intent: Get comments on a LinkedIn post
    question: What comments have been left on a LinkedIn post?
  phrasing_ops: 25
  slug: orthogonal-aviato-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The Baseten Model APIs API from Orthogonal — 2 operation(s) for baseten model apis.
  name: Orthogonal Baseten Model APIs API
  phrasing_intents:
  - id: baseten_POST__v1_chat_completions
    intent: Send a chat conversation to a model
    question: How do I send a conversation to a Baseten model and get a completion back?
  - id: baseten_GET__v1_models
    intent: List available models and pricing
    question: Which models are available to call and what do they cost?
  phrasing_ops: 2
  slug: orthogonal-baseten-model-apis-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Brand.dev API API from Orthogonal — 13 operation(s) for brand.dev api.
  name: Orthogonal Brand.dev API
  phrasing_intents:
  - id: brand_dev_POST__v1_brand_ai_query
    intent: Extract data points from a brand's website with AI
    question: Can AI pull specific data points out of a brand's website?
  - id: brand_dev_GET__v1_brand_retrieve_by_ticker
    intent: Look up a brand by stock ticker
    question: How do I get a company's brand profile from its stock ticker symbol?
  - id: brand_dev_GET__v1_brand_naics
    intent: Classify a brand into a NAICS code
    question: What NAICS code fits a given brand?
  - id: brand_dev_GET__v1_brand_styleguide
    intent: Extract a brand's design system
    question: Can I pull a brand's design system from its website?
  - id: brand_dev_GET__v1_brand_transaction_identifier
    intent: Identify transaction brands from a payment
    question: How do I identify which brand a transaction came from?
  - id: brand_dev_GET__v1_brand_retrieve_simplified
    intent: Get a brand's essential data
    question: Can I get just the essential brand fields?
  - id: brand_dev_POST__v1_brand_ai_products
    intent: Extract product information from a brand's site
    question: Can AI extract product information from a brand's website?
  - id: brand_dev_GET__v1_brand_fonts
    intent: Extract a brand's fonts
    question: Which fonts does a brand use on its website?
  phrasing_ops: 13
  slug: orthogonal-brand-dev-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Bytemine API from Orthogonal — 23 operation(s) for bytemine.
  name: Orthogonal Bytemine API
  phrasing_intents:
  - id: bytemine_POST__v1_company_lookalikes
    intent: Find companies similar to domains
    question: Which companies are most similar to a given domain?
  - id: bytemine_POST__crawl_diff
    intent: Compare a page's content to a snapshot
    question: How do I see what changed on a page since my last snapshot?
  - id: bytemine_POST__v1_icp_builder
    intent: Describe an ideal customer profile
    question: How do I describe my ideal customer profile in plain text?
  - id: bytemine_POST__contacts_unlock
    intent: Unlock full contact details
    question: How do I get emails, phones and social profiles for a prospect PID?
  - id: bytemine_POST__crawl_start
    intent: Crawl a website with sitemap discovery
    question: Can I start a site crawl that discovers its sitemap and goes to a set depth?
  - id: bytemine_POST__signals_funding
    intent: Search real-time funding signals
    question: Have any startups raised funding recently, and can I filter by round type?
  - id: bytemine_POST__contacts_enrich
    intent: Enrich a single contact's details
    question: Can I fill in a person's contact details starting from just their email address?
  - id: bytemine_POST__crawl_map
    intent: Discover all URLs on a site
    question: How do I discover every URL on a website?
  phrasing_ops: 23
  slug: orthogonal-bytemine-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The CaptainData API from Orthogonal — 7 operation(s) for captaindata.
  name: Orthogonal Captain Data API
  phrasing_intents:
  - id: captaindata_GET__people_find
    intent: Find people by name
    question: How do I find a person's profile by name?
  - id: captaindata_GET__companies_find
    intent: Find a company by name
    question: How do I find a company's profile by its name?
  - id: captaindata_GET__companies_search
    intent: Search companies with a Sales Navigator query
    question: Can I search companies using a LinkedIn Sales Navigator search query?
  - id: captaindata_GET__people_enrich
    intent: Enrich a person profile from a LinkedIn URL
    question: How do I get a full profile from a LinkedIn URL?
  - id: captaindata_GET__people_search
    intent: Search people with a Sales Navigator query
    question: Can I search people using a LinkedIn Sales Navigator search query?
  - id: captaindata_GET__companies_enrich
    intent: Get a company's profile information from a LinkedIn link
    question: Where can I get a complete company profile from its LinkedIn URL?
  - id: captaindata_GET__companies_company_uid_employees
    intent: List a company's employees
    question: Who works at a given company?
  phrasing_ops: 7
  slug: orthogonal-captaindata-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Company Enrich API from Orthogonal — 25 operation(s) for company enrich.
  name: Orthogonal Company Enrich API
  phrasing_intents:
  - id: company_enrich_POST__geo_cities
    intent: Find cities by name or country
    question: Which cities match a name or country?
  - id: company_enrich_GET__positions_autocomplete
    intent: Autocomplete job titles
    question: What job titles start with a word I type?
  - id: company_enrich_GET__technologies_autocomplete
    intent: Autocomplete technology names
    question: What tech stack names start with a word I type?
  - id: company_enrich_POST__geo_countries
    intent: Find countries by name
    question: Which countries match a name?
  - id: company_enrich_GET__people_email
    intent: Resolve a work email for a person
    question: Can I resolve a person's work email from their name?
  - id: company_enrich_POST__companies_similar_count
    intent: Count companies similar to a company
    question: How many companies are similar to one I name?
  - id: company_enrich_GET__people
    intent: Get a person's profile by ID
    question: What does the profile of a person look like?
  - id: company_enrich_POST__companies_search_scroll
    intent: Search companies with cursor pagination
    question: Can I page through a large company search with a cursor?
  phrasing_ops: 26
  slug: orthogonal-company-enrich-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The ContactOut API from Orthogonal — 7 operation(s) for contactout.
  name: Orthogonal Contact Out API
  phrasing_intents:
  - id: contactout_GET__v1_email_enrich
    intent: Get a person's profile from an email
    question: Can I find a person's profile from just their email address?
  - id: contactout_GET__v1_people_linkedin
    intent: Get contact details for a LinkedIn profile
    question: Can I pull the contact details of a person from their LinkedIn profile?
  - id: contactout_GET__v1_linkedin_enrich
    intent: Get full profile details from a LinkedIn profile
    question: Can I get a person's email, phone, work history and education from a LinkedIn profile?
  - id: contactout_POST__v1_people_enrich
    intent: Enrich a person from name, email or phone
    question: Can I enrich a person's profile using just their name, email or phone number?
  - id: contactout_POST__v1_domain_enrich
    intent: Get company information from a domain
    question: Can I get company information from a domain name?
  - id: contactout_POST__v1_people_count
    intent: Count people matching search criteria
    question: How many profiles match a set of search criteria?
  - id: contactout_POST__v1_people_linkedin_batch
    intent: Get contact details for up to 30 LinkedIn profiles
    question: Can I get contact details for up to 30 LinkedIn profiles in one request?
  phrasing_ops: 7
  slug: orthogonal-contactout-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Context.dev API from Orthogonal — 26 operation(s) for context.dev.
  name: Orthogonal Context.dev API
  phrasing_intents:
  - id: context_dev_GET__web_fonts
    intent: List font families a website uses
    question: Which font families does a website load?
  - id: context_dev_GET__web_scrape_html
    intent: Get the raw HTML of a page
    question: How do I get the raw HTML of a web page?
  - id: context_dev_GET__web_scrape_images
    intent: List all images on a page
    question: Which images does a website display?
  - id: context_dev_GET__web_scrape_markdown
    intent: Convert a page's HTML to Markdown
    question: How do I turn a web page's HTML into Markdown?
  - id: context_dev_GET__web_scrape_sitemap
    intent: Crawl a website's sitemap
    question: What URLs does a website have in its sitemap?
  - id: context_dev_GET__web_styleguide
    intent: Extract a website's design system
    question: What colors, fonts and components does a website use?
  - id: context_dev_POST__brand_ai_products
    intent: Extract products from a brand's website
    question: How do I pull product information from a brand's site with AI?
  - id: context_dev_GET__brand_retrieve_by_email
    intent: Find a brand from an email address
    question: How do I find a company's information from an email address?
  phrasing_ops: 26
  slug: orthogonal-context-dev-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Coresignal API from Orthogonal — 21 operation(s) for coresignal.
  name: Orthogonal Coresignal API
  phrasing_intents:
  - id: coresignal_POST__v2_job_base_search_filter_preview
    intent: Preview job search results
    question: Can I see a summary of job search results before fetching them?
  - id: coresignal_GET__v2_company_base_collect_profile_url_
    intent: Get a company profile from a URL
    question: How do I get a company's profile from its professional network URL?
  - id: coresignal_GET__v2_company_multi_source_collect_company_id_
    intent: Get a comprehensive company profile by ID
    question: Can I get the most complete company profile from its numeric ID?
  - id: coresignal_GET__v2_company_multi_source_collect_profile_url_
    intent: Get a multi-source company profile from a URL
    question: Can I get a company's profile from its URL with data from several sources?
  - id: coresignal_GET__v2_employee_multi_source_collect_employee_id_
    intent: Get a comprehensive employee profile by ID
    question: Can I get the most complete employee profile from their numeric ID?
  - id: coresignal_GET__v2_employee_post_collect_post_id_
    intent: Get a professional network post by ID
    question: How do I fetch a full professional network post from its numeric ID?
  - id: coresignal_GET__v2_employee_multi_source_collect_profile_url_
    intent: Get a multi-source employee profile from a URL
    question: Can I get an employee's profile from their URL with data from several sources?
  - id: coresignal_GET__v2_employee_base_collect_profile_url_
    intent: Get an employee profile from a URL
    question: How do I get an employee's profile from their professional network URL?
  phrasing_ops: 21
  slug: orthogonal-coresignal-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Crustdata API from Orthogonal — 7 operation(s) for crustdata.
  name: Orthogonal Crustdata API
  phrasing_intents:
  - id: crustdata_POST__screener_companydb_search
    intent: Search companies with advanced filters
    question: How do I find companies that match a set of filters like industry or location?
  - id: crustdata_POST__data_lab_gartner_reviews_Table_
    intent: Get Gartner Peer Insights reviews
    question: Where can I read Gartner Peer Insights reviews for a company?
  - id: crustdata_POST__screener_persondb_search
    intent: Search professional profiles with filters
    question: How do I find people by job title and employer using a search?
  - id: crustdata_POST__data_lab_job_listings_Table_
    intent: Get job listings
    question: Where can I get job listings from Crustdata's database?
  - id: crustdata_GET__screener_company
    intent: Enrich companies with full company data
    question: How do I get detailed firmographic data for a company from its domain?
  - id: crustdata_GET__screener_person_enrich
    intent: Enrich a person's profile
    question: How do I enrich a contact when all I have is their LinkedIn URL?
  - id: crustdata_POST__screener_identify_
    intent: Identify companies in the Crustdata database
    question: How do I match a company domain or name to its Crustdata record?
  phrasing_ops: 7
  slug: orthogonal-crustdata-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Didit API API from Orthogonal — 6 operation(s) for didit api.
  name: Orthogonal Didit API
  phrasing_intents:
  - id: didit_POST__v3_phone_check
    intent: Verify a phone verification code
    question: How do I confirm the one-time code a user received on their phone?
  - id: didit_POST__v3_email_send
    intent: Send an email verification code
    question: How do I send a one-time code to a user's email address?
  - id: didit_POST__v3_aml
    intent: Screen an individual or company for sanctions
    question: How do I screen a person or company against sanctions lists?
  - id: didit_POST__v3_email_check
    intent: Verify an email verification code
    question: How do I confirm the one-time code a user received in their email?
  - id: didit_POST__v3_database_validation
    intent: Validate identity data against authoritative sources
    question: How do I confirm a user's name and birth date against official records?
  - id: didit_POST__v3_phone_send
    intent: Send a phone verification code
    question: How do I send a one-time code to a user's phone number?
  phrasing_ops: 6
  slug: orthogonal-didit-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Edges API from Orthogonal — 42 operation(s) for edges.
  name: Orthogonal Edges API
  phrasing_intents:
  - id: edges_POST__actions_salesnavigator_search_company_metrics_run_live
    intent: Count results of a Sales Navigator company search
    question: How many companies would a Sales Navigator search return?
  - id: edges_POST__actions_linkedin_find_company_url_run_live
    intent: Find a company's LinkedIn page from its name
    question: How do I find a company's LinkedIn page from its name or domain?
  - id: edges_POST__actions_linkedin_extract_post_likers_run_live
    intent: Extract users who liked a LinkedIn post
    question: Who liked a particular LinkedIn post?
  - id: edges_POST__actions_linkedin_extract_job_run_live
    intent: Extract details from a LinkedIn job posting
    question: How do I get the title, company and location of a LinkedIn job?
  - id: edges_POST__actions_linkedin_extract_people_skills_run_live
    intent: Extract skills from a LinkedIn profile
    question: What skills are listed on a LinkedIn profile?
  - id: edges_POST__actions_linkedin_extract_people_educations_run_live
    intent: Extract education history from a profile
    question: Which schools and degrees are on a LinkedIn profile?
  - id: edges_POST__actions_linkedin_find_profile_url_run_live
    intent: Find a person's LinkedIn profile URL
    question: How do I find a person's LinkedIn profile from their name?
  - id: edges_POST__actions_salesnavigator_extract_leads_list_run_live
    intent: Extract leads from a Sales Navigator leads list
    question: How do I pull the leads from a saved leads list in Sales Navigator?
  phrasing_ops: 42
  slug: orthogonal-edges-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Fantastic Jobs API from Orthogonal — 2 operation(s) for fantastic jobs.
  name: Orthogonal Fantastic Jobs API
  phrasing_intents:
  - id: fantastic_jobs_GET__v1_active_jb
    intent: List new fantastic jobs
    question: What fantastic jobs have been posted on LinkedIn, Wellfound and Y Combinator?
  - id: fantastic_jobs_GET__v1_active_ats
    intent: List new fantastic jobs from company career pages
    question: What fantastic jobs are new from company career pages?
  phrasing_ops: 2
  slug: orthogonal-fantastic-jobs-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Fiber AI API API from Orthogonal — 92 operation(s) for fiber ai api.
  name: Orthogonal Fiber AI API
  phrasing_intents:
  - id: fiber_POST__v1_contact_details_batch_start
    intent: Reveal contact details for up to 2000 people in one batch
    question: Can I get email and phone numbers for a whole list of people at once?
  - id: fiber_POST__v1_scouting_report
    intent: Generate a scouting report for a company
    question: Can I get a news and media report on a company I'm scouting?
  - id: fiber_POST__v1_combined_search_count
    intent: Count matching companies and people in one call
    question: Can I get the total number of companies and people matching my filters in a single request?
  - id: fiber_POST__v1_twitter_handle_to_linkedin_single
    intent: Resolve a Twitter handle to a LinkedIn profile
    question: Can I find the LinkedIn profile behind a Twitter handle?
  - id: fiber_POST__v1_instagram_user_posts
    intent: Fetch an Instagram user's posts
    question: Can I pull the posts from an Instagram account?
  - id: fiber_POST__v1_people_search_count
    intent: Count people profiles matching filters
    question: How many people profiles match my search filters?
  - id: fiber_POST__v1_contact_details_turbo_sync
    intent: Fast contact reveal with the premium stack
    question: Is there a faster way to get a person's email and phone number?
  - id: fiber_POST__v1_tiktok_song_videos
    intent: Find videos using a TikTok song
    question: Which TikTok videos use a particular song?
  phrasing_ops: 92
  slug: orthogonal-fiber-ai-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Findymail API from Orthogonal — 14 operation(s) for findymail.
  name: Orthogonal Findymail API
  phrasing_intents:
  - id: findymail_POST__api_search_business_profile
    intent: Find an email from a business profile URL
    question: How do I get a contact's email from their company website or LinkedIn page?
  - id: findymail_POST__api_technologies
    intent: Get a company's technology stack
    question: What software stack does a company use?
  - id: findymail_POST__api_search_phone
    intent: Find a phone number from a LinkedIn URL
    question: How do I find a phone number from a LinkedIn profile link?
  - id: findymail_GET__api_intellimatch_status
    intent: Check an Intellimatch export
    question: Has my Intellimatch export finished?
  - id: findymail_POST__api_search_employees
    intent: Find people by company and title
    question: Who works at a given company with a particular job title?
  - id: findymail_POST__api_lookalike_search
    intent: Find companies like one domain
    question: Which companies are similar to my seed domain?
  - id: findymail_POST__api_verify
    intent: Verify an email address
    question: How do I check whether an email address is valid?
  - id: findymail_POST__api_search_company
    intent: Find company data from a LinkedIn URL
    question: How do I get company data from a LinkedIn URL?
  phrasing_ops: 14
  slug: orthogonal-findymail-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The FullEnrich API from Orthogonal — 8 operation(s) for fullenrich.
  name: Orthogonal Full Enrich API
  phrasing_intents:
  - id: fullenrich_POST__contact_enrich_bulk
    intent: Enrich up to 100 B2B contacts
    question: How do I enrich a batch of B2B contacts in one request?
  - id: fullenrich_POST__company_lookup
    intent: Look up a company by domain or network ID
    question: How do I look up a company's profile from its domain name?
  - id: fullenrich_POST__people_search
    intent: Search people by job title or company
    question: How do I find the VP of sales at a given company?
  - id: fullenrich_POST__people_lookup
    intent: Look up a single person by network ID
    question: How do I look up one person's profile from their professional network URL?
  - id: fullenrich_POST__contact_reverse_email_bulk
    intent: Identify people and companies from email addresses
    question: How do I find who owns an email address and which company they work for?
  - id: fullenrich_POST__company_search
    intent: Search companies by industry or headcount
    question: How do I find companies in a given industry with a certain headcount?
  - id: fullenrich_GET__contact_enrich_bulk_enrichment_id_
    intent: Get results of a bulk contact enrichment
    question: How do I retrieve the results of a bulk contact enrichment I started?
  - id: fullenrich_GET__contact_reverse_email_bulk_enrichment_id_
    intent: Get results of a reverse email lookup
    question: How do I retrieve the people and companies found from a batch of email addresses?
  phrasing_ops: 8
  slug: orthogonal-fullenrich-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Fundable API from Orthogonal — 13 operation(s) for fundable.
  name: Orthogonal Fundable API
  phrasing_intents:
  - id: fundable_GET__industry_search
    intent: Search industry permalinks for filtering
    question: Which industry permalinks can I use to filter funding rounds?
  - id: fundable_GET__location_search
    intent: Search location permalinks for filtering
    question: Which location permalinks can I use to filter funding rounds?
  - id: fundable_GET__company_deals
    intent: Get a company's full funding history
    question: What funding rounds has a company had in total?
  - id: fundable_GET__deals_id_
    intent: Get one funding round by id
    question: How do I look up a single funding round by its id?
  - id: fundable_GET__investor
    intent: Get an investor's profile by id
    question: What does the profile of a single investor contain once I have their id?
  - id: fundable_GET__investor_search
    intent: Search investors by fuzzy match
    question: Can I find an investor's id with a fuzzy match?
  - id: fundable_POST__deals
    intent: Search funding rounds with filters
    question: How do I search funding rounds with filters?
  - id: fundable_GET__company
    intent: Get a company's profile with its latest round
    question: How do I get one company's profile together with its most recent funding round?
  phrasing_ops: 13
  slug: orthogonal-fundable-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Happenstance API from Orthogonal — 2 operation(s) for happenstance.
  name: Orthogonal Happenstance API
  phrasing_intents:
  - id: happenstance_POST__v1_research
    intent: Start a person research request
    question: How do I start a background check on a person?
  - id: happenstance_GET__v1_research_research_id_
    intent: Get a research request's status and results
    question: Has my person research request finished?
  phrasing_ops: 2
  slug: orthogonal-happenstance-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Icypeas API from Orthogonal — 16 operation(s) for icypeas.
  name: Orthogonal Icypeas API
  phrasing_intents:
  - id: icypeas_POST__api_url_search_company
    intent: Find a company's LinkedIn page URL
    question: What's the LinkedIn page URL for a company if I only have its name or domain?
  - id: icypeas_POST__api_reverse_email_lookup
    intent: Identify a person from a professional email
    question: Who owns this professional email address, and what's their LinkedIn profile?
  - id: icypeas_POST__api_email_verification
    intent: Verify an email address for deliverability
    question: Is an email address deliverable before I send to it?
  - id: icypeas_POST__api_bulk_search
    intent: Start a bulk search
    question: Can I submit a bulk search with up to 5000 rows?
  - id: icypeas_POST__api_reverse_email_lookups
    intent: Identify people from a batch of professional emails
    question: Can I reverse-lookup up to 50 work emails in a single call?
  - id: icypeas_POST__api_find_companies_count
    intent: Count companies matching a query
    question: How many companies in the lead database match my filters?
  - id: icypeas_POST__api_find_companies
    intent: Search the lead database for companies
    question: Which companies in the lead database match my filters?
  - id: icypeas_POST__api_search_files_read
    intent: List bulk search files and their progress
    question: How far along are my bulk search files?
  phrasing_ops: 16
  slug: orthogonal-icypeas-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Influencers Club API from Orthogonal — 22 operation(s) for influencers club.
  name: Orthogonal Influencers Club API
  phrasing_intents:
  - id: influencers_club_GET__public_v1_discovery_classifier_locations_twitter_
    intent: Get Twitter location codes for filtering
    question: Which Twitter location codes can I use to filter creators by country?
  - id: influencers_club_GET__public_v1_discovery_classifier_locations_twitch_
    intent: Get Twitch location codes for filtering
    question: Which Twitch location codes can I use to filter streamers by region?
  - id: influencers_club_GET__public_v1_discovery_classifier_audience_brand_names_
    intent: Get brand names for filtering creators
    question: Which brand names can I filter Instagram creators by?
  - id: influencers_club_GET__public_v1_discovery_classifier_audience_brand_categories_
    intent: Get brand categories for filtering
    question: Which brand categories like Sports or Fashion can I filter creators by?
  - id: influencers_club_POST__public_v1_creators_enrich_email_
    intent: Enrich a creator by email address
    question: Can I enrich a creator's profile from just their email address?
  - id: influencers_club_GET__public_v1_discovery_classifier_yt_topics_
    intent: Get YouTube topic categories
    question: Which YouTube topic categories and subtopics can I use to discover creators?
  - id: influencers_club_GET__public_v1_discovery_classifier_brands_
    intent: Get the full brand list for filtering
    question: What is the complete list of brand names I can filter creators by?
  - id: influencers_club_GET__public_v1_discovery_classifier_languages_
    intent: Get supported languages for filtering
    question: Which languages and language codes can I filter creators by?
  phrasing_ops: 22
  slug: orthogonal-influencers-club-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Leadsforge API from Orthogonal — 31 operation(s) for leadsforge.
  name: Orthogonal Leadsforge API
  phrasing_intents:
  - id: leadsforge_GET__enrichment_jobs
    intent: List email enrichment jobs
    question: Which email enrichment jobs have I run?
  - id: leadsforge_GET__enrichment_jobs_jobID_results
    intent: Get results of an email enrichment job
    question: Where do I get the email addresses a completed email enrichment job found?
  - id: leadsforge_GET__enrichment_jobs_jobID_
    intent: Check the status of an email enrichment job
    question: Has my email enrichment job finished yet?
  - id: leadsforge_GET__company_followers_jobs_jobID_
    intent: Check the status of a company followers job
    question: Is my company followers job finished?
  - id: leadsforge_GET__company_followers_filters_countries
    intent: List countries for company followers filtering
    question: Which countries can I filter company followers by?
  - id: leadsforge_GET__company_followers_filters_departments
    intent: List departments for company followers filtering
    question: Which departments can I filter company followers by?
  - id: leadsforge_GET__company_followers_filters_levels
    intent: List seniority levels for company followers filtering
    question: Which seniority levels can I filter company followers by?
  - id: leadsforge_GET__lookalikes_filters_departments
    intent: List departments for lookalike filtering
    question: Which departments can I filter lookalike companies by?
  phrasing_ops: 31
  slug: orthogonal-leadsforge-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Linkup API API from Orthogonal — 2 operation(s) for linkup api.
  name: Orthogonal Linkup API
  phrasing_intents:
  - id: linkup_POST__search
    intent: Search web content through Linkup
    question: How do I search web content through the Linkup API?
  - id: linkup_POST__fetch
    intent: Fetch a single webpage by URL
    question: How do I fetch a single webpage from a URL?
  phrasing_ops: 2
  slug: orthogonal-linkup-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Massive Web API API from Orthogonal — 12 operation(s) for massive web api.
  name: Orthogonal Massive Web API
  phrasing_intents:
  - id: joinmassive_GET__search
    intent: Search the web or AI index
    question: How do I search the web through Massive?
  - id: joinmassive_GET__search_results
    intent: Get results of a queued web search
    question: Did my queued web search finish?
  - id: joinmassive_POST__search_batches
    intent: Queue many web searches at once
    question: Can I queue up to 1000 web searches in one request?
  - id: joinmassive_GET__search_batches
    intent: Check status of batch web searches
    question: Which of my batch web searches have finished?
  - id: joinmassive_GET__search_devices
    intent: List devices for web search emulation
    question: Which devices can I emulate for web searches?
  - id: joinmassive_GET__ai_completions
    intent: Get an LLM completion
    question: How do I get the answer from an LLM conversation I queued?
  - id: joinmassive_POST__ai_batches
    intent: Queue many LLM conversations at once
    question: Can I queue up to 1000 LLM prompts in one request?
  - id: joinmassive_GET__ai_batches
    intent: Check status of batch AI conversations
    question: Which of my batch AI conversations are done?
  phrasing_ops: 15
  slug: orthogonal-massive-web-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Notte API from Orthogonal — 14 operation(s) for notte.
  name: Orthogonal Notte API
  phrasing_intents:
  - id: notte_GET__sessions_session_id_cookies
    intent: List cookies in a browser session
    question: What cookies are set in a Notte browser session?
  - id: notte_POST__sessions_session_id_cookies
    intent: Set cookies in a browser session
    question: How do I set cookies in a browser session?
  - id: notte_GET__sessions_session_id_network_logs
    intent: Get network request and response logs
    question: What network requests and responses did a browser session make?
  - id: notte_POST__sessions_session_id_page_observe
    intent: Observe the current page state and actions
    question: What elements and actions are available on the current page?
  - id: notte_POST__sessions_session_id_page_screenshot
    intent: Take a screenshot of the current page
    question: How do I take a screenshot of the current page?
  - id: notte_DELETE__sessions_session_id_stop
    intent: Stop and clean up a browser session
    question: How do I stop and clean up a browser session?
  - id: notte_POST__scrape_from_html
    intent: Extract structured content from raw HTML
    question: Can I extract structured data from HTML without opening a browser?
  - id: notte_POST__agents_start
    intent: Start an AI agent to complete a browser task
    question: How do I start an AI agent to fill a form or complete a task?
  phrasing_ops: 15
  slug: orthogonal-notte-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Nyne.ai API from Orthogonal — 14 operation(s) for nyne.ai.
  name: Orthogonal Nyne.ai API
  phrasing_intents:
  - id: nyne_GET__person_enrichment
    intent: Check person enrichment results
    question: Did the person enrichment I started finish?
  - id: nyne_POST__person_enrichment
    intent: Start person enrichment
    question: How do I enrich a person's profile with company and role data?
  - id: nyne_POST__company_funding
    intent: Start company funding retrieval
    question: How do I retrieve a company's investment history and funding rounds?
  - id: nyne_GET__company_funding
    intent: Check company funding results
    question: What is the funding history for a company I looked up?
  - id: nyne_POST__company_funders
    intent: Start company funders retrieval
    question: How do I find who is investing in a company?
  - id: nyne_GET__company_funders
    intent: List a company's funders
    question: Who are the investors that funded a company?
  - id: nyne_GET__person_social_profiles
    intent: Check a person's social profiles
    question: Did the social profile lookup for a person finish?
  - id: nyne_POST__person_social_profiles
    intent: Start social profiles retrieval
    question: How do I find all social media profiles for a person?
  phrasing_ops: 28
  slug: orthogonal-nyne-ai-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Ocean.io API from Orthogonal — 8 operation(s) for ocean.io.
  name: Orthogonal Ocean.io API
  phrasing_intents:
  - id: ocean_io_POST__v3_search_companies
    intent: Search companies by industry, size and location
    question: Which companies in a given industry and location can I find?
  - id: ocean_io_POST__v2_warmup_companies
    intent: Check which companies are available to enrich
    question: Which companies in Ocean.io are ready to be looked up?
  - id: ocean_io_POST__v2_enrich_person
    intent: Enrich a person with company and skills data
    question: Can I get a person's company and skills from their email?
  - id: ocean_io_POST__v2_lookup_companies
    intent: Lookup and enrich up to 1,000 companies by domain
    question: Can I enrich a batch of companies from their domains?
  - id: ocean_io_POST__v2_lookup_people
    intent: Lookup and enrich up to 1,000 people
    question: Can I enrich a batch of people by LinkedIn handle?
  - id: ocean_io_POST__v2_enrich_company
    intent: Enrich a company with company data
    question: Can I get a company's full profile from its name?
  - id: ocean_io_GET__v2_data_fields
    intent: List valid filter values for Ocean.io searches
    question: What industries and locations can I search companies by?
  - id: ocean_io_POST__v3_search_people
    intent: Search people by job title, seniority and skills
    question: Which people have a given job title and seniority level?
  phrasing_ops: 8
  slug: orthogonal-ocean-io-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Olostep API API from Orthogonal — 12 operation(s) for olostep api.
  name: Orthogonal Olostep API
  phrasing_intents:
  - id: olostep_GET__v1_scrapes_scrape_id_
    intent: Get a web scrape result
    question: How do I retrieve the scraped content from a web scrape?
  - id: olostep_GET__v1_retrieve
    intent: Retrieve processed crawl or batch content
    question: How do I fetch the page content from a processed crawl or batch?
  - id: olostep_GET__v1_batches_batch_id_
    intent: Get a batch's status and progress
    question: How far along is a batch I started?
  - id: olostep_POST__v1_answers
    intent: Ask an AI to search and browse web pages
    question: Can an AI search and browse web pages to answer a question?
  - id: olostep_GET__v1_crawls_crawl_id_pages
    intent: List pages of a crawl
    question: Which pages did a crawl visit?
  - id: olostep_POST__v1_maps
    intent: Get all URLs on a website
    question: How do I get every URL on a website?
  - id: olostep_GET__v1_batches_batch_id_items
    intent: List items processed in a batch
    question: What items were processed in a batch?
  - id: olostep_GET__v1_answers_answer_id_
    intent: Get a completed AI answer
    question: How do I retrieve an answer an AI already gave?
  phrasing_ops: 12
  slug: orthogonal-olostep-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The OpenFunnel API from Orthogonal — 7 operation(s) for openfunnel.
  name: Orthogonal Open Funnel API
  phrasing_intents:
  - id: openfunnel_POST__api_v2_account_batch
    intent: Fetch company account records in bulk
    question: Can I pull full account records for a list of company IDs at once?
  - id: openfunnel_POST__api_v1_people_filtered_people
    intent: List people IDs matching filters
    question: Which people IDs match a set of filters?
  - id: openfunnel_GET__api_v1_account_search_by_traits
    intent: Search companies by natural-language traits
    question: Can I search companies by industry or product in plain English?
  - id: openfunnel_POST__api_v2_account_filtered_accounts
    intent: List company IDs matching filters
    question: Which company IDs match a set of account filters?
  - id: openfunnel_GET__api_v2_account_filters
    intent: List available company account filters
    question: What fields and values can I filter company accounts by?
  - id: openfunnel_GET__api_v1_people_filters
    intent: List available people filters
    question: What fields and values can I filter people by?
  - id: openfunnel_POST__api_v1_enrich_deep_enrich
    intent: Start a background enrichment run for a domain
    question: Can I kick off a background enrichment run for a company domain?
  phrasing_ops: 7
  slug: orthogonal-openfunnel-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Openmart API from Orthogonal — 4 operation(s) for openmart.
  name: Orthogonal Openmart API
  phrasing_intents:
  - id: openmart_POST__api_v1_search_only_ids
    intent: Get only business IDs from a search
    question: Can I get just the business IDs from a search without full records?
  - id: openmart_POST__api_v1_search
    intent: Search local businesses by natural language
    question: How do I find local businesses with a natural language query?
  - id: openmart_POST__api_v1_enrich_company
    intent: Enrich a company from a website or social link
    question: Can I enrich a company's profile from its website URL?
  - id: openmart_GET__api_v1_business_records_list_id_type_
    intent: Fetch full business records by ID type
    question: How do I fetch full business records for a list of IDs?
  phrasing_ops: 4
  slug: orthogonal-openmart-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The People Data Labs API from Orthogonal — 6 operation(s) for people data labs.
  name: Orthogonal People Data Labs API
  phrasing_intents:
  - id: peopledatalabs_GET__v5_person_identify
    intent: Find a person by a partial name
    question: How do I find a person when I only have a first name and maybe a company?
  - id: peopledatalabs_GET__v5_ip_enrich
    intent: Enrich an IP address with company and location
    question: Which company and country is an IP address associated with?
  - id: peopledatalabs_GET__v5_person_enrich
    intent: Enrich a person by email or LinkedIn
    question: Can I get a full profile for someone from just their email?
  - id: peopledatalabs_GET__v5_company_enrich
    intent: Enrich a company by website or ticker
    question: Can I get a company profile from its website?
  - id: peopledatalabs_POST__v5_person_search
    intent: Search people with SQL or Elasticsearch
    question: Can I search people with an SQL query?
  - id: peopledatalabs_POST__v5_company_search
    intent: Search companies with SQL or Elasticsearch
    question: Can I search companies with an SQL query?
  phrasing_ops: 6
  slug: orthogonal-people-data-labs-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Precip AI - Hyperlocal Weather Data API API from Orthogonal — 16 operation(s) for precip ai - hyperlocal weather data api.
  name: Orthogonal Precip AI - Hyperlocal Weather Data API
  phrasing_intents:
  - id: precip_GET__api_v1_solar_radiation_hourly
    intent: Get hourly solar radiation
    question: How much solar radiation is falling on a location each hour?
  - id: precip_GET__api_v1_temp_0_10cm_hourly
    intent: Get hourly soil temperature
    question: What is the soil temperature at 0-10cm depth each hour?
  - id: precip_GET__api_v1_wind_speed_hourly
    intent: Get hourly wind speed
    question: How fast is the wind blowing each hour?
  - id: precip_GET__api_v1_specific_humidity_hourly
    intent: Get hourly specific humidity
    question: What is the specific humidity at each hour?
  - id: precip_GET__api_v1_soil_moisture_daily
    intent: Get daily soil moisture
    question: What percentage of soil moisture capacity does the topsoil hold each day?
  - id: precip_GET__api_v1_recent_rain
    intent: Get details of the latest rain event
    question: What happened in the most recent precipitation event?
  - id: precip_GET__api_v1_daily
    intent: Get daily precipitation for a range
    question: What was the total precipitation each day over a time range?
  - id: precip_GET__api_v1_wind_speed_gust_hourly
    intent: Get hourly wind gust speed
    question: How strong are the wind gusts each hour?
  phrasing_ops: 16
  slug: orthogonal-precip-ai-hyperlocal-weather-data-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The PredictLeads API from Orthogonal — 23 operation(s) for predictleads.
  name: Orthogonal Predict Leads API
  phrasing_intents:
  - id: predictleads_GET__v3_companies_company_id_or_domain_similar_companies
    intent: Find companies similar to one
    question: Which companies are most similar to a given startup?
  - id: predictleads_GET__v3_companies_company_id_or_domain_website_evolution
    intent: Track a company's website changes
    question: How has a company's website changed over time?
  - id: predictleads_GET__v3_news_events_id_
    intent: Get a single news event
    question: What happened in a specific news event?
  - id: predictleads_GET__v3_products_id_
    intent: Get a single product
    question: What are the details of one product?
  - id: predictleads_GET__v3_companies_company_id_or_domain_financing_events
    intent: List a company's funding events
    question: Which funding rounds has a company raised?
  - id: predictleads_GET__v3_companies_id_or_domain_
    intent: Get a company profile by ID or domain
    question: What do you know about a company from its ID or domain?
  - id: predictleads_GET__v3_discover_job_openings
    intent: Search job openings across all companies
    question: Which job openings exist across all companies?
  - id: predictleads_GET__v3_companies_company_id_or_domain_job_openings
    intent: List a company's job openings
    question: What jobs are open at a specific company?
  phrasing_ops: 23
  slug: orthogonal-predictleads-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Riveter API API from Orthogonal — 5 operation(s) for riveter api.
  name: Orthogonal Riveter API
  phrasing_intents:
  - id: riveter_GET__v1_run_status
    intent: Check a project run's status
    question: Is my Riveter project run still in progress?
  - id: riveter_GET__v1_run_data
    intent: Get the data from a completed run
    question: Where do I get the processed data after a run finishes?
  - id: riveter_POST__v1_stop_run
    intent: Stop a running project run
    question: Can I halt a project run that is still running?
  - id: riveter_POST__v1_run
    intent: Start a project run
    question: How do I kick off a new Riveter project run?
  - id: riveter_POST__v1_scrape
    intent: Scrape a webpage's text
    question: Can Riveter pull the text content of a webpage for me?
  phrasing_ops: 5
  slug: orthogonal-riveter-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The RocketReach API from Orthogonal — 6 operation(s) for rocketreach.
  name: Orthogonal Rocket Reach API
  phrasing_intents:
  - id: rocketreach_GET__profile_company_lookup
    intent: Look up a person and their company
    question: Can I get a person's profile and their company's data in one request?
  - id: rocketreach_POST__person_search
    intent: Search people by name, title or company
    question: How do I find people by name, title or company?
  - id: rocketreach_GET__person_lookup
    intent: Look up a person by name, email or LinkedIn
    question: Can I look up a person by email or LinkedIn URL?
  - id: rocketreach_GET__company_lookup_
    intent: Look up a company by name, domain or ID
    question: Can I look up a company by domain or ID?
  - id: rocketreach_GET__person_checkStatus
    intent: Check a pending person lookup
    question: Is my pending person lookup done yet?
  - id: rocketreach_POST__searchCompany
    intent: Search companies by industry, size or revenue
    question: How do I find companies by industry or revenue?
  phrasing_ops: 6
  slug: orthogonal-rocketreach-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Scrape Creators API from Orthogonal — 107 operation(s) for scrape creators.
  name: Orthogonal Scrape Creators API
  slug: orthogonal-scrape-creators-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The ScrapeGraphAI API from Orthogonal — 9 operation(s) for scrapegraphai.
  name: Orthogonal Scrape Graph AI API
  phrasing_intents:
  - id: scrapegraphai_POST__api_monitor_id_pause
    intent: Pause a monitor
    question: How do I temporarily stop a monitor that is running?
  - id: scrapegraphai_POST__api_crawl
    intent: Crawl a website from a seed URL
    question: How do I crawl a website starting from a seed URL?
  - id: scrapegraphai_GET__api_monitor_id_
    intent: Get a monitor's details
    question: What is the configuration of a specific monitor?
  - id: scrapegraphai_PATCH__api_monitor_id_
    intent: Update a monitor's configuration
    question: How do I change the interval or URL of an existing monitor?
  - id: scrapegraphai_DELETE__api_monitor_id_
    intent: Delete a monitor
    question: How do I delete a monitor I no longer need?
  - id: scrapegraphai_POST__api_monitor
    intent: Create a monitor
    question: How do I set up a monitor to track changes on a URL?
  - id: scrapegraphai_POST__api_extract
    intent: Extract structured data from a URL
    question: How do I extract structured data from a webpage with an LLM prompt?
  - id: scrapegraphai_GET__api_monitor_id_activity
    intent: Get a monitor's tick activity
    question: What changes has a monitor detected in its ticks?
  phrasing_ops: 11
  slug: orthogonal-scrapegraphai-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Seltz API from Orthogonal — 1 operation(s) for seltz.
  name: Orthogonal Seltz API
  phrasing_intents:
  - id: seltz_POST__v1_search
    intent: Search the web and return matching documents
    question: How do I search the web and get back matching documents with URLs and content?
  phrasing_ops: 1
  slug: orthogonal-seltz-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Serper API from Orthogonal — 12 operation(s) for serper.
  name: Orthogonal Serper API
  phrasing_intents:
  - id: serper_POST__lens
    intent: Identify an object from a photo
    question: How do I find out what an object in a photo is?
  - id: serper_POST__images
    intent: Search Google Images for a term
    question: How do I find pictures of a thing on Google Images?
  - id: serper_POST__autocomplete
    intent: Get Google search suggestions
    question: What does Google suggest when I type a prefix into the search bar?
  - id: serper_POST__search
    intent: Search Google and return organic results
    question: How do I get Google's organic search results for a query?
  - id: serper_POST__news
    intent: Search Google News articles
    question: How do I find news articles about a topic?
  - id: serper_POST__scholar
    intent: Search Google Scholar for papers
    question: How do I find academic papers on a subject?
  - id: serper_POST__videos
    intent: Search Google Videos for a term
    question: How do I find videos on a topic?
  - id: serper_POST__maps
    intent: Search Google Maps for places
    question: How do I find businesses on a map by name?
  phrasing_ops: 12
  slug: orthogonal-serper-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Serper Scrape API from Orthogonal — 1 operation(s) for serper scrape.
  name: Orthogonal Serper Scrape API
  phrasing_intents:
  - id: serper_scrape_POST__
    intent: Scrape a webpage and extract its text
    question: How do I turn a messy webpage into clean text or markdown?
  phrasing_ops: 1
  slug: orthogonal-serper-scrape-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Signalbase API from Orthogonal — 9 operation(s) for signalbase.
  name: Orthogonal Signalbase API
  phrasing_intents:
  - id: signalbase_GET__signals_funding
    intent: List funding round signals
    question: Which startups raised funding recently?
  - id: signalbase_POST__csv_enrichment
    intent: Enrich a list of companies
    question: How do I enrich a batch of company names with hiring and funding signals?
  - id: signalbase_GET__csv_enrichment_jobId_
    intent: Check a batch enrichment job
    question: Has my company enrichment job finished?
  - id: signalbase_GET__signals_hiring
    intent: List hiring signals from open job postings
    question: Which companies have open job postings right now?
  - id: signalbase_GET__signals_investors
    intent: List investors like VCs, angels and PE firms
    question: Which venture capital firms, angels or corporate investors are out there?
  - id: signalbase_GET__companies
    intent: Browse and search companies
    question: How do I browse companies by industry, size or location?
  - id: signalbase_GET__signals_job_changes
    intent: List job change signals
    question: Who has recently changed jobs in a particular department or seniority level?
  - id: signalbase_GET__signals_acquisitions
    intent: List company acquisition signals
    question: Which companies have been acquired recently?
  phrasing_ops: 9
  slug: orthogonal-signalbase-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Sixtyfour API API from Orthogonal — 4 operation(s) for sixtyfour api.
  name: Orthogonal Sixtyfour API
  phrasing_intents:
  - id: sixtyfour_POST__enrich_company
    intent: Enrich company data and find people
    question: Can I get more data about a company and find people at it?
  - id: sixtyfour_POST__find_email
    intent: Find a lead's email address
    question: How do I find the email of a lead?
  - id: sixtyfour_POST__find_phone
    intent: Find a lead's phone number
    question: Can I discover a lead's phone number?
  - id: sixtyfour_POST__enrich_lead
    intent: Enrich a lead with contact details
    question: Can I get a lead's contact information?
  phrasing_ops: 4
  slug: orthogonal-sixtyfour-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Tako API from Orthogonal — 6 operation(s) for tako.
  name: Orthogonal Tako API
  phrasing_intents:
  - id: tako_POST__v1_beta_visualize
    intent: Visualize data as an interactive Knowledge Card
    question: How do I turn my own data into an interactive Tako Knowledge Card?
  - id: tako_POST__v1_knowledge_search
    intent: Search Knowledge Cards with natural language
    question: Can I search for data visualizations with a natural language question?
  - id: tako_POST__v1_thin_viz_create_
    intent: Create an embeddable Knowledge Card from data
    question: How do I create a custom embeddable Knowledge Card from my own data?
  - id: tako_GET__v1_tako_tools_description
    intent: List Tako search tool capabilities and topics
    question: Which data topics can I search with Tako?
  - id: tako_GET__v1_beta_chart_insights
    intent: Get AI insights from a Knowledge Card
    question: Can AI analyze a Knowledge Card and give me insights?
  - id: tako_GET__v1_thin_viz_default_schema_
    intent: List Knowledge Card chart templates
    question: What chart templates can I use to build Knowledge Cards?
  phrasing_ops: 6
  slug: orthogonal-tako-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Tavily API API from Orthogonal — 6 operation(s) for tavily api.
  name: Orthogonal Tavily API
  phrasing_intents:
  - id: tavily_GET__research_request_id_
    intent: Check a research task's status
    question: Has my Tavily research request finished?
  - id: tavily_POST__research
    intent: Run a comprehensive research task
    question: How do I ask Tavily to research a topic for me?
  - id: tavily_POST__crawl
    intent: Crawl a website's links
    question: Can I crawl a website's links like a graph traversal?
  - id: tavily_POST__search
    intent: Search the web with Tavily
    question: How do I search the web through Tavily?
  - id: tavily_POST__map
    intent: Map a website's structure
    question: Can I map a website's structure by traversing its pages?
  - id: tavily_POST__extract
    intent: Extract content from URLs
    question: How do I extract content from a list of URLs?
  phrasing_ops: 6
  slug: orthogonal-tavily-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Tomba API API from Orthogonal — 20 operation(s) for tomba api.
  name: Orthogonal Tomba API
  phrasing_intents:
  - id: tomba_GET__v1_people_find
    intent: Find a person from an email
    question: Who is the person behind a given email address?
  - id: tomba_GET__v1_combined_find
    intent: Find a person and their company from an email
    question: Can I get both the person and their company from one email?
  - id: tomba_GET__v1_email_count
    intent: Count a domain's email addresses by department
    question: How many employees does a company have, broken down by department?
  - id: tomba_GET__v1_author_finder
    intent: Find a blog author's email from the URL
    question: Who wrote a blog post, given its URL?
  - id: tomba_GET__v1_location
    intent: Map a domain's employees by location
    question: Where are the employees of a company located?
  - id: tomba_GET__v1_email_sources
    intent: Find where an email was found on the web
    question: Which websites contain a particular email address?
  - id: tomba_GET__v1_phone_finder
    intent: Find phone numbers linked to an email or domain
    question: What phone number is linked to an email address?
  - id: tomba_GET__v1_email_format
    intent: Get a domain's email format pattern
    question: What format does a company use for its email addresses?
  phrasing_ops: 20
  slug: orthogonal-tomba-api-api
- baseURL: https://api.orthogonal.com/v1
  baseurl_source: declared
  description: The Voygr API from Orthogonal — 1 operation(s) for voygr.
  name: Orthogonal Voygr API
  phrasing_intents:
  - id: voygr_POST__v1_business_status
    intent: Check whether a business exists and is open
    question: Is there a business at a given address and is it open?
  phrasing_ops: 1
  slug: orthogonal-voygr-api
artifact_total: 77
collections:
- collection_type: open
  name: Orthogonal Account API
  slug: open-orthogonal-account-api
- collection_type: open
  name: Orthogonal Account Discovery API
  slug: open-orthogonal-discovery-api
- collection_type: open
  name: Orthogonal Account Run API
  slug: open-orthogonal-run-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.orthogonal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orthogonal.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.orthogonal.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.orthogonal.com/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.orthogonal.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://orthogonal.com/dashboard
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orthogonal.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orthogonal.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orthogonal-sh
- group: docs
  href: https://artifacts.apis.io/orthogonal/openapi/_original/orthogonal-openapi.yaml
  title: ''
  type: OpenAPI
  url: openapi/_original/orthogonal-openapi.yaml
- group: other
  href: https://artifacts.apis.io/orthogonal/overlays/orthogonal-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orthogonal-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/orthogonal/packages/orthogonal-packages.yml
  title: ''
  type: Packages
  url: packages/orthogonal-packages.yml
- group: build
  href: https://artifacts.apis.io/orthogonal/packages/orthogonal-packages.yml
  title: ''
  type: SDKs
  url: packages/orthogonal-packages.yml
- group: build
  href: https://artifacts.apis.io/orthogonal/cli/orthogonal-cli.yml
  title: ''
  type: CLI
  url: cli/orthogonal-cli.yml
- group: agent
  href: https://artifacts.apis.io/orthogonal/mcp/orthogonal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orthogonal-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orthogonal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/orthogonal/llms/orthogonal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orthogonal-llms.txt
- group: agent
  href: https://artifacts.apis.io/orthogonal/well-known/orthogonal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orthogonal-well-known.yml
- group: auth
  href: https://artifacts.apis.io/orthogonal/authentication/orthogonal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orthogonal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orthogonal/scopes/orthogonal-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orthogonal-scopes.yml
- group: design
  href: https://artifacts.apis.io/orthogonal/conventions/orthogonal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orthogonal-conventions.yml
- group: design
  href: https://artifacts.apis.io/orthogonal/errors/orthogonal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orthogonal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orthogonal/conformance/orthogonal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orthogonal-conformance.yml
- group: design
  href: https://artifacts.apis.io/orthogonal/lifecycle/orthogonal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orthogonal-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/orthogonal/sandbox/orthogonal-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/orthogonal-sandbox.yml
- group: design
  href: https://artifacts.apis.io/orthogonal/data-model/orthogonal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orthogonal-data-model.yml
- group: auth
  href: https://artifacts.apis.io/orthogonal/security/orthogonal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orthogonal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orthogonal/security/orthogonal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orthogonal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orthogonal/security/orthogonal-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/orthogonal-vulnerability-disclosure.yml
- group: docs
  href: https://artifacts.apis.io/orthogonal/openapi/_original/orthogonal-marketplace-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/orthogonal-marketplace-openapi.json
- group: other
  href: https://artifacts.apis.io/orthogonal/overlays/orthogonal-marketplace-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orthogonal-marketplace-overlay.yaml
- group: other
  href: https://artifacts.apis.io/orthogonal/a2a/orthogonal-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/orthogonal-a2a.yml
- group: build
  href: https://artifacts.apis.io/orthogonal/mcp/orthogonal-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/orthogonal-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/orthogonal/plans/orthogonal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orthogonal-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orthogonal/rate-limits/orthogonal-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orthogonal-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orthogonal/finops/orthogonal-finops.yml
  title: ''
  type: FinOps
  url: finops/orthogonal-finops.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orthogonal.com/
- group: company
  title: ''
  type: Blog
  url: https://www.orthogonal.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.orthogonal.com/
- group: commercial
  href: https://artifacts.apis.io/orthogonal/terms/orthogonal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orthogonal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orthogonal/privacy/orthogonal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orthogonal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orthogonal/eligibility/orthogonal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orthogonal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/orthogonal/ai-preferences/orthogonal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/orthogonal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/orthogonal/data-license/orthogonal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orthogonal-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/orthogonal-sh/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/orthogonal-sh/orthogonal-plugins
created: '2026-07-17'
description: Orthogonal is a unified API and payment layer for AI agents, backed by Pantera Capital and Y Combinator. An agent describes what it needs in natural language and Orthogonal returns the right service from a catalog of 40+ third-party APIs (web search, data enrichment, scraping, email finding/verification, identity), then proxies the call and meters a per-call price. Access is available through a REST API (api.orthogonal.com), a TypeScript SDK (@orth/sdk), a Python SDK (orth), a CLI (@orth/cli), and an official hosted MCP server (mcp.orthogonal.com) for Claude, Cursor, and other agents. Billing is prepaid credits or pay-per-call stablecoin micropayments over x402 (USDC on Base) and MPP (USDC.e on Tempo). Orthogonal also publishes an open library of 88 installable Agent Skills.
finops:
- has_sources: true
  method: probed
  name: Orthogonal Finops
  primary_unit: ''
  service_category: ''
  slug: orthogonal-finops
  template: false
image: https://orthogonal.sh/logo.jpg
layout: provider
mcp_servers:
- description: Official hosted, remote MCP server that gives any MCP-compatible client (Claude, Cursor, etc.) natural-language discovery and pay-per-call execution across Orthogonal's catalog of 40+ third-party APIs
  name: Orthogonal
  slug: orthogonal
modified: '2026-08-14'
name: Orthogonal
nav: Providers
network: true
overview: 'Orthogonal publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 61 APIs, including Account API, Discovery API, Run API, and 58 more. Tagged areas include Company, AI Agents, API Discovery, API Marketplace, and Agentic Payments.


  The Orthogonal catalog on APIs.io includes 1 Spectral governance ruleset.


  Orthogonal''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, CLI, authentication, and 39 more developer resources.'
plans:
- name: Orthogonal Plans Pricing
  plan_count: 2
  slug: orthogonal-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Orthogonal Rate Limits
  slug: orthogonal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Orthogonal API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 4
  slug: orthogonal-rules
scopes:
- name: Orthogonal Scopes
  scope_count: 7
  slug: orthogonal-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.74
      facet: regulatory
      mean: 19.5
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.96
  coverage:
    artifact_dirs: 41
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 45.2
    developer_ergonomics: 51.2
    discoverability: 71.7
    operational_transparency: 26.2
  previous_composite: 50.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 4.9
      total: 61
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/orthogonal/orthogonal-2026-08-07T190954.png
security:
- kind: authentication
  name: Orthogonal Authentication
  slug: orthogonal-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Orthogonal Domain Security
  slug: orthogonal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Orthogonal Vulnerability Disclosure
  slug: orthogonal-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: comprehensive-enrichment
  slug: orthogonal-comprehensive-enrichment
  url: https://artifacts.apis.io/orthogonal/skills/orthogonal-comprehensive-enrichment.md
- name: lead-enrichment
  slug: orthogonal-lead-enrichment
  url: https://artifacts.apis.io/orthogonal/skills/orthogonal-lead-enrichment.md
- name: search
  slug: orthogonal-search
  url: https://artifacts.apis.io/orthogonal/skills/orthogonal-search.md
- name: Orthogonal
  slug: orthogonal-wellknown-agent-skill
  url: https://artifacts.apis.io/orthogonal/skills/orthogonal-wellknown-agent-skill.md
slug: orthogonal
tags:
- Company
- AI Agents
- API Discovery
- API Marketplace
- Agentic Payments
- MCP
- Data Enrichment
- Cryptocurrency
- Stablecoins
- A2A
website: https://www.orthogonal.com/
---
