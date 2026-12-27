---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/notsy-com-mx/llms/notsy-com-mx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notsy-com-mx-llms.txt
- group: other
  href: https://artifacts.apis.io/notsy-com-mx/hosts/notsy-com-mx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notsy-com-mx-hosts.yml
- group: other
  href: https://artifacts.apis.io/notsy-com-mx/vendors/notsy-com-mx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notsy-com-mx-vendors.yml
- group: auth
  href: https://artifacts.apis.io/notsy-com-mx/security/notsy-com-mx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notsy-com-mx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notsy.com.mx/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notsy.com.mx/aviso-privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notsy.com.mx/terminos-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notsy.com.mx/aviso-privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notsy.com.mx/terminos-condiciones
- group: start
  title: ''
  type: SignUp
  url: https://app.notsy.com.mx/register?intent=customer_care&landing_url=%2F
- group: start
  title: ''
  type: Login
  url: https://app.notsy.com.mx/login
coverage:
  checked: '2026-11-19'
  detail: The provider's website presents only HTML pages without any machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://notsy.com.mx/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Notsy provides an AI-powered virtual assistant for businesses, integrating with WhatsApp, Instagram, and Facebook to automate customer interactions, appointment scheduling, quotations, invoicing, and social media publishing. It offers credit‑based plans, supports Mexican tax invoicing (CFDI), and includes tools for multi‑channel communication and workflow automation.
image: https://notsy.com.mx/og-social-activation-es.png
layout: provider
modified: '2026-11-19'
name: Notsy
nav: Providers
network: true
overview: 'Notsy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Messaging, CRM, and Mexico.


  Notsy''s developer surface includes signup flow and 10 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.32
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Notsy Domain Security
  slug: notsy-com-mx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notsy-com-mx
tags:
- Artificial Intelligence
- Automation
- Messaging
- CRM
- Mexico
website: https://notsy.com.mx/
---
