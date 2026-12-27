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
api_count: 1
apis:
- description: Public website provides information about Neurofenix services but no machine‑readable API contract was found.
  name: Neurofenix API
  slug: neurofenix-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/neurofenix/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/neurofenix/hosts/neurofenix-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neurofenix-hosts.yml
- group: other
  href: https://artifacts.apis.io/neurofenix/vendors/neurofenix-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neurofenix-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.neurofenix.com/new-patient-onboarding
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Neurofenix
- group: auth
  href: https://artifacts.apis.io/neurofenix/security/neurofenix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neurofenix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.neurofenix.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neurofenix.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neurofenix.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.neurofenix.com/faq-frequently-asked-questions
coverage:
  checked: '2026-12-16'
  detail: The provider's website and docs are public HTML only; no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was discovered.
  evidence:
  - status: 200
    url: https://www.neurofenix.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Neurofenix provides at‑home stroke therapy using a dedicated virtual therapist. The company offers a wearable device and a cloud‑based platform that guides patients through rehabilitation exercises, tracks progress, and enables clinicians to monitor outcomes remotely. Their solution aims to improve recovery rates, increase accessibility, and reduce the need for in‑person therapy sessions, leveraging AI‑driven feedback and personalized therapy plans.
image: https://cdn.prod.website-files.com/65d49fd64c5af512a588719e/66d724d51996e37fea8244a0_Neurofenix.jpg
layout: provider
modified: '2026-12-16'
name: Neurofenix
nav: Providers
network: true
overview: 'Neurofenix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Rehabilitation, Wearables, Telehealth, and Artificial Intelligence.


  Neurofenix''s developer surface includes getting-started guide, support, and 8 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 12.1
      score: 7.7
      weight: 0.15
    base: 14.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neurofenix Domain Security
  slug: neurofenix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neurofenix
tags:
- Health
- Rehabilitation
- Wearables
- Telehealth
- Artificial Intelligence
website: https://www.neurofenix.com
---
