---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sololearn/plans/sololearn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sololearn-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/sololearn/security/sololearn-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sololearn-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sololearn/llms/sololearn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sololearn-llms.txt
- group: other
  href: https://artifacts.apis.io/sololearn/hosts/sololearn-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sololearn-hosts.yml
- group: other
  href: https://artifacts.apis.io/sololearn/vendors/sololearn-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sololearn-vendors.yml
- group: build
  href: https://artifacts.apis.io/sololearn/packages/sololearn-packages.yml
  title: ''
  type: SDKs
  url: packages/sololearn-packages.yml
- group: build
  href: https://artifacts.apis.io/sololearn/packages/sololearn-packages.yml
  title: ''
  type: Packages
  url: packages/sololearn-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sololearn.com/en/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sololearn.com/en/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sololearn.com/en/plans
- group: start
  title: ''
  type: Login
  url: https://www.sololearn.com/en/users/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.sololearn.com/en/guides
- group: auth
  href: https://artifacts.apis.io/sololearn/security/sololearn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sololearn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sololearn/security/sololearn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sololearn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sololearn.com/
coverage:
  checked: '2026-12-22'
  detail: Provider's documentation consists of HTML pages without a machine‑readable OpenAPI, AsyncAPI, or GraphQL spec.
  evidence:
  - status: 200
    url: https://www.sololearn.com/en/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: SoloLearn is a mobile‑first learning platform that offers free, interactive coding courses across dozens of programming languages. Users can learn through bite‑size lessons, quizzes, code‑playgrounds, and community challenges, earning certificates and points as they progress. The platform targets beginners and experienced developers alike, providing a gamified experience on web and mobile apps.
image: https://blob.sololearn.com/avatars/sololearn.png
layout: provider
modified: '2026-12-22'
name: SoloLearn
nav: Providers
network: true
overview: 'SoloLearn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Coding, Mobile, Community, and Gamified.


  SoloLearn''s developer surface includes pricing, documentation, and 13 more developer resources.'
plans:
- name: SoloLearn Plans Pricing
  plan_count: 4
  slug: sololearn-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 18.4
      score: 24.1
      weight: 0.15
    base: 22.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SoloLearn Domain Security
  slug: sololearn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SoloLearn Vulnerability Disclosure
  slug: sololearn-vulnerability-disclosure
  summary_line: no policy recorded
slug: sololearn
tags:
- Education
- Coding
- Mobile
- Community
- Gamified
website: https://www.sololearn.com/
---
