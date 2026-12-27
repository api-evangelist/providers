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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/mysivi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/mysivi/hosts/mysivi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mysivi-hosts.yml
- group: other
  href: https://artifacts.apis.io/mysivi/vendors/mysivi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mysivi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mysivi/security/mysivi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mysivi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mysivi.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mysivi.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mysivi.ai/terms
- group: company
  title: ''
  type: Blog
  url: https://www.mysivi.ai/blog
- group: other
  title: ''
  type: Business
  url: https://www.mysivi.ai/business
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.mysivi.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: MySivi is an AI‑powered English speaking practice platform based in Bangalore, India. It offers learners real‑time conversation sessions with human speaking partners, augmented by AI feedback for pronunciation, fluency and confidence. Users can access the service via web or mobile apps on iOS and Android, and the platform integrates with popular startup ecosystems and accelerators. MySivi targets both individual learners and businesses seeking to improve employee communication skills, providing a scalable, interactive language learning experience.
image: https://www.mysivi.ai/og-image.png
layout: provider
modified: '2026-12-23'
name: MySivi
nav: Providers
network: true
overview: 'MySivi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Language Learning, Education, Software-as-a-Service, and Bangalore.


  MySivi''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 9.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MySivi Domain Security
  slug: mysivi-domain-security
  summary_line: TLSv1.3
slug: mysivi
tags:
- Artificial Intelligence
- Language Learning
- Education
- Software-as-a-Service
- Bangalore
website: https://www.mysivi.ai/
---
