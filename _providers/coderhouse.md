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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: deployed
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/coderhouse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/coderhouse/plans/coderhouse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coderhouse-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/coderhouse/llms/coderhouse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coderhouse-llms.txt
- group: auth
  href: https://artifacts.apis.io/coderhouse/well-known/coderhouse-ayuda-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coderhouse-ayuda-security.txt
- group: agent
  href: https://artifacts.apis.io/coderhouse/well-known/coderhouse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coderhouse-well-known.yml
- group: other
  href: https://artifacts.apis.io/coderhouse/hosts/coderhouse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coderhouse-hosts.yml
- group: other
  href: https://artifacts.apis.io/coderhouse/vendors/coderhouse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coderhouse-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coderhouse.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coderhouse.com/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coderhouse.com/coderpro/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CoderHouse
- group: auth
  href: https://artifacts.apis.io/coderhouse/security/coderhouse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coderhouse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coderhouse.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://api.coderhouse.com/mcp
  - status: 403
    url: https://data.coderhouse.com/mcp
  - status: 200
    url: https://www.coderhouse.com/
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Coderhouse offers live, cohort‑based online classes in AI engineering and data analytics, taught in English by industry practitioners. Students join real cohorts, receive human feedback, and complete weekly live sessions. The platform emphasizes forward‑deployed skills, providing hands‑on projects and mentorship to help learners apply AI and analytics techniques directly in their careers.
image: https://www.coderhouse.com/home/english/social.webp
layout: provider
modified: '2026-12-14'
name: Coderhouse
nav: Providers
network: true
overview: 'Coderhouse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, E-Learning, AI Engineering, Data Analytics, and Cohort Based.


  Coderhouse''s developer surface includes pricing and 12 more developer resources.'
plans:
- name: Coderhouse Plans Pricing
  plan_count: 2
  slug: coderhouse-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 18.4
      score: 17.1
      weight: 0.15
    base: 18.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 18.1
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Coderhouse Domain Security
  slug: coderhouse-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coderhouse
tags:
- Education
- E-Learning
- AI Engineering
- Data Analytics
- Cohort Based
website: https://www.coderhouse.com/
---
