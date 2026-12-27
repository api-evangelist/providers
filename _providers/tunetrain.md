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
- group: other
  href: https://artifacts.apis.io/tunetrain/hosts/tunetrain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tunetrain-hosts.yml
- group: other
  href: https://artifacts.apis.io/tunetrain/vendors/tunetrain-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tunetrain-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tunetrain.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tunetrain.ai/privacy
- group: auth
  href: https://artifacts.apis.io/tunetrain/security/tunetrain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tunetrain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tunetrain.ai/
- group: commercial
  href: https://artifacts.apis.io/tunetrain/terms/tunetrain-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tunetrain-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tunetrain/privacy/tunetrain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tunetrain-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tunetrain/eligibility/tunetrain-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tunetrain-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tunetrain/data-license/tunetrain-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tunetrain-data-license.yml
coverage:
  checked: '2026-10-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found at api.tunetrain.ai despite probing.
  evidence:
  - status: 200
    url: https://api.tunetrain.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-19'
description: TuneTrain.ai provides a SaaS platform that enables businesses to fine‑tune small language models using their own data. Users can upload datasets in CSV or JSONL, augment them with AI‑generated variations, and apply LLM‑based distillation to improve quality. The service supports popular models such as Llama 3, Mistral, and Phi‑4, offering real‑time training monitoring, model hosting, and secure deployment. Built with enterprise‑grade security, it complies with SOC 2, EU AI Act, and provides extensive documentation and support for AI model customization.
image: https://tunetrain.ai/opengraph-image.png?opengraph-image.6d38a835.png
layout: provider
modified: '2026-10-19'
name: TuneTrain.ai
nav: Providers
network: true
overview: TuneTrain.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Software-as-a-Service, Machine Learning, and Fine-Tuning.
random_paper: 26
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.87
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tunetrain/tunetrain-2026-11-03T145236.png
security:
- kind: domain-security
  name: TuneTrain.ai Domain Security
  slug: tunetrain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tunetrain
tags:
- Company
- Artificial Intelligence
- Software-as-a-Service
- Machine Learning
- Fine-Tuning
website: https://tunetrain.ai/
---
