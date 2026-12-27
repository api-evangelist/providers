---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public Agent API for Emora Health providing therapist matching and care tools.
  name: Emora Health API
  slug: emora-health-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/emorahealth-com/plans/emorahealth-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emorahealth-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/emorahealth-com/vocabulary/emorahealth-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/emorahealth-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/emorahealth-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/emorahealth-com/authentication/emorahealth-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/emorahealth-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/emorahealth-com/conformance/emorahealth-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/emorahealth-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/emorahealth-com/llms/emorahealth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/emorahealth-com-llms.txt
- group: other
  href: https://artifacts.apis.io/emorahealth-com/a2a/emorahealth-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/emorahealth-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/emorahealth-com/well-known/emorahealth-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emorahealth-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/emorahealth-com/hosts/emorahealth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emorahealth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/emorahealth-com/vendors/emorahealth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emorahealth-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emorahealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emorahealth.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.emorahealth.com/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://www.emorahealth.com/for-clinicians/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.emorahealth.com/developers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/emorahealth
- group: auth
  href: https://artifacts.apis.io/emorahealth-com/security/emorahealth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emorahealth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://emorahealth.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://emorahealth.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.emorahealth.com/.well-known/agent-skills/index.json
created: '2026-11-06'
description: Emora Health provides online mental health care for children, teens, and parents, offering therapy, medication management, and ADHD/Autism testing. The platform emphasizes no waitlists, insurance coverage, and low copays, aiming to make mental health services accessible and convenient through a digital portal.
image: https://www.emorahealth.com/cdn-cgi/image/fit=cover%2Cformat=auto%2Cwidth=1200%2Cq=90%2Cdpr=1%2Ch=630%2Cscq=60/https://storage.googleapis.com/payload_cms/emora-preview-card-summer-26.png?v=tiw4dv
layout: provider
modified: '2026-11-06'
name: Emora Health
nav: Providers
network: true
overview: 'Emora Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Telehealth, Pediatrics, and Therapy.


  Emora Health''s developer surface includes authentication, documentation, API reference, and 17 more developer resources.'
plans:
- name: Emora Health Plans Pricing
  plan_count: 1
  slug: emorahealth-com-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 12.1
      score: 18.7
      weight: 0.15
    base: 25.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.3
    catalog_earned_first_party: 8.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 85.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.5
  provenance:
    conformance: first-party
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Emora Health Authentication
  slug: emorahealth-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Emora Health Domain Security
  slug: emorahealth-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: emorahealth-com
tags:
- Company
- Mental Health
- Telehealth
- Pediatrics
- Therapy
website: https://emorahealth.com/
---
