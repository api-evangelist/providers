---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Lead and CRM integration surface. Includes the outbound Lead Forwarding Service (forwards incoming and processed dealership lead data to a third-party vendor as XML or email), inbound Activity Insert/
  name: DealerSocket CRM & Leads API
  provenance: modeled
  slug: dealersocket-crm-leads-api
- description: Inbound customer integration surface. The Customer Update integration modifies customer records in DealerSocket CRM (with insert of not-yet-found customers noted as forthcoming on the public integrati
  name: DealerSocket Customers API
  provenance: modeled
  slug: dealersocket-customers-api
- description: Outbound deal integration surface. Deal Push Basic performs a one-way push of basic deal data (customer, co-buyer, salesperson, and vehicle of interest) to the DMS, and Deal Push Advanced extends it w
  name: DealerSocket Deals & Desking API
  provenance: modeled
  slug: dealersocket-deals-api
- description: Inbound call-tracking and activity-logging surface. CTI Direct Post logs inbound and outbound call information for activity tracking, Call Vendor Direct Post Work Note Update appends call follow-up da
  name: DealerSocket CTI & Activity Logging API
  provenance: modeled
  slug: dealersocket-cti-activity-api
artifact_total: 8
asyncapis:
- description: ''
  name: Dealersocket Outbound Webhooks
  slug: dealersocket-outbound-webhooks
common:
- group: other
  href: https://artifacts.apis.io/dealersocket/hosts/dealersocket-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dealersocket-hosts.yml
- group: other
  href: https://artifacts.apis.io/dealersocket/vendors/dealersocket-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dealersocket-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dealersocket/security/dealersocket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dealersocket-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dealersocket.com
- group: docs
  title: ''
  type: Documentation
  url: https://dealersocket.com/apis/
- group: company
  title: ''
  type: CertifiedPartners
  url: https://dealersocket.com/resources/certified-partners/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.solera.com/solutions/dealers/dealersocket/
- group: design
  href: https://artifacts.apis.io/dealersocket/lifecycle/dealersocket-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dealersocket-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dealersocket.com/
- group: design
  href: https://artifacts.apis.io/dealersocket/asyncapi/dealersocket-outbound-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dealersocket-outbound-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dealersocket/conventions/dealersocket-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dealersocket-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/dealersocket/plans/dealersocket-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dealersocket-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dealersocket/rate-limits/dealersocket-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dealersocket-rate-limits.yml
- group: operate
  title: ''
  type: Support
  url: https://dealersocket.com/support/
- group: company
  title: ''
  type: Blog
  url: https://dealersocket.com/resources/dealersocket-blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://dealersocket.com/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dealersocket.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solera.com/privacy-center/
- group: start
  title: ''
  type: Login
  url: https://www.dealer.solera.com/login/
- group: company
  title: ''
  type: Newsroom
  url: https://dealersocket.com/news/
coverage:
  checked: '2026-10-20'
  detail: DealerSocket's integrations page names lead, customer, deal-push and CTI APIs but endpoints, auth and base URLs are released only to Solera/DealerSocket Certified Partners under contract; api.dealersocket.com answers 405 to an anonymous GET and no contract is served anywhere.
  evidence:
  - status: 200
    url: https://dealersocket.com
  - status: 405
    url: https://api.dealersocket.com/
  reason: partner-login
  state: gated
created: '2026-07-10'
description: DealerSocket is an automotive dealership CRM and Dealer Management System (DMS) software platform for franchise and independent auto dealers, covering customer relationship management, inventory management, websites, digital marketing, and desking/deals. DealerSocket is a Solera company (acquired 2021; part of Solera's Vehicle Solutions line of business). DealerSocket exposes a set of inbound and outbound integration APIs - lead forwarding, deal push to the DMS, customer updates, activity and CTI/call logging - but access is not self-serve. It is delivered through DealerSocket's Certified Partners program (launched 2013, 500-plus integration points) and is application-, contract-, and certification-gated. There is no public developer portal, no published authentication reference, and no public endpoint or base-URL documentation; the logical APIs below are modeled from DealerSocket's public integrations page rather than a self-serve API reference.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dealersocket.png
layout: provider
modified: '2026-08-10'
name: DealerSocket
nav: Providers
network: true
overview: 'DealerSocket is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Dealership, CRM, DMS, and Leads.


  The DealerSocket catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  DealerSocket''s developer surface includes documentation, support, engineering blog, and 17 more developer resources.'
plans:
- name: DealerSocket Plans Pricing
  plan_count: 0
  slug: dealersocket-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: DealerSocket Rate Limits
  slug: dealersocket-rate-limits
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 29.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.71
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 16.3
    discoverability: 80.4
    operational_transparency: 21.4
  previous_composite: 28.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dealersocket/dealersocket-2026-07-25T211514.png
security:
- kind: domain-security
  name: DealerSocket Domain Security
  slug: dealersocket-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dealersocket
tags:
- Automotive
- Dealership
- CRM
- DMS
- Leads
- Inventory
- Deals
- Solera
- Partner API
- Certified Partners
website: https://dealersocket.com
---
