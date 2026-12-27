---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- description: Federated Trusted Research Environment and Sovereign AI platform offering secure data analysis, data lakehouse, federation, TrustOps airlock, and AI Scientist Studio.
  name: Lifebit Platform API
  slug: lifebit-platform-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/lifebit/plans/lifebit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lifebit-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lifebit/llms/lifebit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lifebit-llms.txt
- group: agent
  href: https://artifacts.apis.io/lifebit/well-known/lifebit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lifebit-well-known.yml
- group: other
  href: https://artifacts.apis.io/lifebit/hosts/lifebit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lifebit-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lifebit.ai/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://lifebit.ai/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lifebit-ai
- group: auth
  href: https://artifacts.apis.io/lifebit/security/lifebit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lifebit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lifebit.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://lifebit.ai/platform/
- group: commercial
  title: ''
  type: Pricing
  url: https://lifebit.ai/pricing/
- group: auth
  title: ''
  type: TrustCenter
  url: https://lifebit.ai/trust-center/
- group: company
  title: ''
  type: AboutUs
  url: https://lifebit.ai/about-us/
- group: company
  title: ''
  type: Blog
  url: https://lifebit.ai/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://lifebit.ai/help/
coverage:
  checked: '2026-12-06'
  detail: OpenAPI spec endpoints on api.lifebit.ai returned no content, and no machine‑readable contract was found despite public documentation.
  evidence:
  - status: 0
    url: https://api.lifebit.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Lifebit provides a federated trusted research environment and sovereign AI platform for biomedical data. It enables secure analysis where data lives, offering a data lakehouse, federation, trust‑ops airlock, AI scientist studio, and tools for drug target validation, real‑time safety surveillance, and rapid data products. The platform serves governments, pharma, health systems, and biobanks across 30+ countries.
image: https://lifebit.ai/wp-content/uploads/2026/09/lifebit-og-home.png
layout: provider
modified: '2026-12-05'
name: Lifebit
nav: Providers
network: true
overview: 'Lifebit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Federated Data, Biomedical AI, Health Tech, and Cloud Platform.


  Lifebit''s developer surface includes documentation, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Lifebit Plans Pricing
  plan_count: 3
  slug: lifebit-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 12.1
      score: 13.9
      weight: 0.15
    base: 18.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.84
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lifebit/lifebit-2026-12-08T224624.png
security:
- kind: domain-security
  name: Lifebit Domain Security
  slug: lifebit-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lifebit
tags:
- Company
- Federated Data
- Biomedical AI
- Health Tech
- Cloud Platform
website: https://lifebit.ai/
---
