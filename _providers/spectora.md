---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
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
    event_surface_described: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.spectora.com/r
- group: company
  title: ''
  type: BlogRSS
  url: https://www.spectora.com/r/rss.xml
- group: auth
  href: https://artifacts.apis.io/spectora/security/spectora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectora-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spectora.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spectora-home-inspection-software
- group: docs
  title: ''
  type: Documentation
  url: https://support.spectora.com/en/collections/903201-integrations
- group: other
  title: ''
  type: Zapier
  url: https://support.spectora.com/en/articles/5949874-using-the-zapier-integration
- group: design
  title: ''
  type: Webhooks
  url: https://support.spectora.com/en/articles/6723168-advanced-actions-choose-an-action-and-add-details
- group: commercial
  href: https://artifacts.apis.io/spectora/plans/spectora-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spectora-plans-pricing.yml
created: '2026-07-04'
description: 'Spectora is home inspection software used by more than 10,000 inspectors to build inspection reports, schedule jobs, manage clients and agents, run a website, take payments, and automate follow-up. Spectora does NOT publish a public, self-serve developer REST API and there is no developer portal, API reference, or API keys for third-party programmatic access as of this writing. Integration with outside systems is instead delivered three ways: (1) a Zapier integration (requires the paid Spectora Advanced add-on) that fires triggers when agent or client contacts are created or updated; (2) outbound webhooks configured through Advanced Actions that POST event data to a URL you supply (e.g. Zapier, Make, or your own endpoint); and (3) a fixed set of named, vendor-built partner integrations (QuickBooks Online, Google Calendar, Google Drive, Mailchimp, HomeBinder, RecallChek, Repair Pricer, Blipp Reviews, InterNACHI BuyBack, and call-center partners). All of these are configuration-time
  connectors and one-way (outbound) event flows rather than a documented request/response API you can call.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spectora.png
layout: provider
modified: '2026-10-06'
name: Spectora
nav: Providers
network: true
overview: 'Spectora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Home Inspection, Inspection Reports, Field Service Management, Real Estate, and Scheduling.


  Spectora''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
plans:
- name: Spectora Plans Pricing
  plan_count: 4
  slug: spectora-plans-pricing
random_paper: 25
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.65
  coverage:
    artifact_dirs: 6
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spectora/spectora-2026-09-02T160352.png
security:
- kind: domain-security
  name: Spectora Domain Security
  slug: spectora-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spectora
tags:
- Home Inspection
- Inspection Reports
- Field Service Management
- Real Estate
- Scheduling
- Webhook
- Zapier
website: https://www.spectora.com/
---
