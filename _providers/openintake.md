---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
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
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.openintake.ai/
- group: agent
  href: https://artifacts.apis.io/openintake/llms/openintake-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openintake-llms.txt
- group: other
  href: https://artifacts.apis.io/openintake/hosts/openintake-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/openintake-hosts.yml
- group: build
  href: https://artifacts.apis.io/openintake/integrations/openintake-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/openintake-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/openintake/vendors/openintake-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/openintake-vendors.yml
- group: auth
  href: https://artifacts.apis.io/openintake/security/openintake-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openintake-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openintake.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.openintake.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openintake.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openintake.ai/terms
coverage:
  checked: '2026-12-23'
  detail: OpenIntake sells a fully managed legal-intake service with no public API, docs or pricing; its llms.txt and sitemap list only marketing and legal pages, dev.openintake.ai is a staff login screen, and the only machine-readable contract observed is an unadvertised FastAPI application schema on api.openintake.ai, which the company does not document as a developer API.
  evidence:
  - status: 200
    url: https://www.openintake.ai/llms.txt
  - status: 200
    url: https://www.openintake.ai/sitemap.xml
  - status: 200
    url: https://dev.openintake.ai/
  - status: 200
    url: https://api.openintake.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: OpenIntake is a Y Combinator-backed, fully managed AI intake platform for law firms. It answers, qualifies and books leads 24/7 across phone calls, SMS, email, web chat, intake forms, WhatsApp, Messenger and Instagram, scores each lead against firm-specific criteria, places outbound callbacks to web leads, and pushes transcripts and booked consultations into case management and CRM systems such as Clio, Filevine, Litify, MyCase, Salesforce and HubSpot.
image: https://openintake.ai/og-image.png
layout: provider
modified: '2026-12-23'
name: OpenIntake
nav: Providers
network: true
overview: 'OpenIntake is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Legal Intake, Artificial Intelligence, and Voice AI.


  OpenIntake''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
plans:
- name: OpenIntake Plans Pricing
  plan_count: 0
  slug: openintake-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: OpenIntake Rate Limits
  slug: openintake-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 17.9
      score: 9.0
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OpenIntake Domain Security
  slug: openintake-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openintake
tags:
- Company
- Legal Tech
- Legal Intake
- Artificial Intelligence
- Voice AI
- Lead Management
- Law Firms
website: https://www.openintake.ai/
---
