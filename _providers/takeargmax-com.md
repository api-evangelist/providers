---
access_model:
  confidence: low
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
api_count: 1
apis:
- description: Argmax provides on-device speech and language model APIs, documented at the Argmax Docs site.
  name: Argmax API
  slug: argmax-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/takeargmax-com/well-known/takeargmax-com-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/takeargmax-com-status-security.txt
- group: commercial
  href: https://artifacts.apis.io/takeargmax-com/plans/takeargmax-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/takeargmax-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/takeargmax-com/well-known/takeargmax-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/takeargmax-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/takeargmax-com/hosts/takeargmax-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/takeargmax-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/takeargmax-com/vendors/takeargmax-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/takeargmax-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.argmaxinc.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.argmaxinc.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/argmaxinc
- group: auth
  href: https://artifacts.apis.io/takeargmax-com/security/takeargmax-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/takeargmax-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.takeargmax.com/
- group: company
  title: ''
  type: Blog
  url: https://www.argmaxinc.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://app.argmaxinc.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://app.argmaxinc.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.argmaxinc.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://argmaxinc.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.argmaxinc.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.argmaxinc.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.argmaxinc.com
- group: other
  href: https://artifacts.apis.io/takeargmax-com/privacy/takeargmax-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/takeargmax-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/takeargmax-com/compliance/takeargmax-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/takeargmax-com-compliance.yml
coverage:
  checked: '2026-10-29'
  detail: Documentation site renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://app.argmaxinc.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Argmax provides AI-powered speech and language models for developers, offering cloud-based APIs for real-time transcription, speaker diarization, custom vocabularies, and model management. Their platform supports multiple SDKs, on-premise licensing, and integrates with various applications to enable advanced audio processing and analytics. Backed by General Catalyst, Argmax serves enterprises seeking scalable, high-accuracy speech solutions.
image: https://cdn.prod.website-files.com/677fd5c33a098b58d447e17b/678ec5cb674cb149d3c4c026_Argmax-OpenGraph.png
layout: provider
modified: '2026-10-29'
name: Argmax
nav: Providers
network: true
overview: 'Argmax is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Speech, and Language Models.


  Argmax''s developer surface includes engineering blog, documentation, getting-started guide, pricing, and 16 more developer resources.'
plans:
- name: Argmax Plans Pricing
  plan_count: 4
  slug: takeargmax-com-plans-pricing
random_paper: 25
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    base: 29.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/takeargmax-com/takeargmax-com-2026-11-03T144310.png
security:
- kind: domain-security
  name: Argmax Domain Security
  slug: takeargmax-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: takeargmax-com
tags:
- Company
- Artificial Intelligence
- Speech
- Language Models
website: https://www.takeargmax.com/
---
