---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for OKDOC AI e‑signature platform
  name: OKDOC AI API
  slug: okdoc-ai-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/okdocai-com/plans/okdocai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/okdocai-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://okdocai.com/security
- group: agent
  href: https://artifacts.apis.io/okdocai-com/llms/okdocai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/okdocai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/okdocai-com/well-known/okdocai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/okdocai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/okdocai-com/hosts/okdocai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/okdocai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/okdocai-com/vendors/okdocai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/okdocai-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://okdocai.com/terms
- group: auth
  title: ''
  type: Security
  url: https://okdocai.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://okdocai.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://okdocai.com/pricing
- group: start
  title: ''
  type: Login
  url: https://okdocai.com/login
- group: company
  title: ''
  type: Blog
  url: https://okdocai.com/blog
- group: auth
  href: https://artifacts.apis.io/okdocai-com/security/okdocai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/okdocai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/okdocai-com/security/okdocai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/okdocai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/okdocai-com/security/okdocai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okdocai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://okdocai.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://okdocai.com/api/mcp
  - status: 401
    url: https://ar.okdocai.com/api/mcp
  - status: 401
    url: https://fr.okdocai.com/api/mcp
  - status: 401
    url: https://he.okdocai.com/api/mcp
  - status: 200
    url: https://okdocai.com/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: OKDOC AI provides a smart e‑signature platform that leverages AI to streamline the entire contract lifecycle—from quote generation to document signing and payment collection. Users can upload or generate documents, track real‑time engagement, receive nudges, and close deals faster. The service includes features like heatmaps of document interaction, WhatsApp notifications, and integrated payment processing, all while maintaining first‑party data privacy.
image: https://okdocai.com/opengraph-image
layout: provider
modified: '2026-11-19'
name: OKDOC AI
nav: Providers
network: true
overview: 'OKDOC AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Signature, Artificial Intelligence, Document Automation, and Software-as-a-Service.


  OKDOC AI''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
plans:
- name: OKDOC AI Plans Pricing
  plan_count: 4
  slug: okdocai-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 23.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OKDOC AI Domain Security
  slug: okdocai-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OKDOC AI Vulnerability Disclosure
  slug: okdocai-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: OKDOC AI Trust Center
  slug: okdocai-com-trust-center
  summary_line: PCI DSS
slug: okdocai-com
tags:
- Company
- E-Signature
- Artificial Intelligence
- Document Automation
- Software-as-a-Service
website: https://okdocai.com/
---
