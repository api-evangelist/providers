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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/dreamscapelearn/llms/dreamscapelearn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dreamscapelearn-llms.txt
- group: other
  href: https://artifacts.apis.io/dreamscapelearn/hosts/dreamscapelearn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dreamscapelearn-hosts.yml
- group: other
  href: https://artifacts.apis.io/dreamscapelearn/vendors/dreamscapelearn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dreamscapelearn-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dreamscapelearn.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/dreamscapelearn/security/dreamscapelearn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreamscapelearn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dreamscapelearn.com
- group: other
  href: https://artifacts.apis.io/dreamscapelearn/privacy/dreamscapelearn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dreamscapelearn-privacy-policy.yml
coverage:
  checked: '2026-10-24'
  detail: The provider's website does not expose any developer or API documentation.
  evidence:
  - status: 200
    url: https://www.dreamscapelearn.com
  reason: no-developer-program
  state: none
created: '2026-10-24'
description: Dreamscape Learn provides immersive, cinematic learning experiences that transport students into virtual worlds where they become scientists, explorers, and investigators. By integrating VR curricula aligned to educational standards, the platform enhances engagement, critical thinking, and retention across K‑12 and higher education. Partner institutions report measurable gains in performance and persistence, supported by research from Arizona State University.
image: https://static.wixstatic.com/media/761417_eab5fd8068df4e3aacdad8509358f971~mv2.jpg/v1/fill/w_2500,h_1667,al_c/761417_eab5fd8068df4e3aacdad8509358f971~mv2.jpg
layout: provider
modified: '2026-10-24'
name: Dreamscapelearn
nav: Providers
network: true
overview: Dreamscapelearn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Virtual Reality, Immersive Learning, K-12, and Higher Education.
random_paper: 15
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.4
      score: 7.0
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dreamscapelearn/dreamscapelearn-2026-11-03T131035.png
security:
- kind: domain-security
  name: Dreamscapelearn Domain Security
  slug: dreamscapelearn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dreamscapelearn
tags:
- Education
- Virtual Reality
- Immersive Learning
- K-12
- Higher Education
- Company
website: https://www.dreamscapelearn.com
---
