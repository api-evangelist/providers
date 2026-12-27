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
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/technische-universit-t-m-nchen/security/technische-universit-t-m-nchen-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/technische-universit-t-m-nchen-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/technische-universit-t-m-nchen/llms/technische-universit-t-m-nchen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/technische-universit-t-m-nchen-llms.txt
- group: other
  href: https://artifacts.apis.io/technische-universit-t-m-nchen/a2a/technische-universit-t-m-nchen-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/technische-universit-t-m-nchen-a2a.yml
- group: auth
  href: https://artifacts.apis.io/technische-universit-t-m-nchen/well-known/technische-universit-t-m-nchen-tum-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/technische-universit-t-m-nchen-tum-security.txt
- group: auth
  href: https://artifacts.apis.io/technische-universit-t-m-nchen/well-known/technische-universit-t-m-nchen-nav-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/technische-universit-t-m-nchen-nav-security.txt
- group: agent
  href: https://artifacts.apis.io/technische-universit-t-m-nchen/well-known/technische-universit-t-m-nchen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/technische-universit-t-m-nchen-well-known.yml
- group: other
  href: https://artifacts.apis.io/technische-universit-t-m-nchen/hosts/technische-universit-t-m-nchen-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/technische-universit-t-m-nchen-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.community.tum.de/nutzungsbedingungen/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.community.tum.de/datenschutz/
- group: start
  title: ''
  type: Login
  url: https://www.tum.de/die-tum/kontakt-und-anfahrt/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tum
- group: auth
  href: https://artifacts.apis.io/technische-universit-t-m-nchen/security/technische-universit-t-m-nchen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/technische-universit-t-m-nchen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/technische-universit-t-m-nchen/security/technische-universit-t-m-nchen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/technische-universit-t-m-nchen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tum.de
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.tum.de
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Technische Universität München (TUM) is a leading research university in Munich, Germany, offering a wide range of study programs in engineering, natural sciences, life sciences, medicine, and humanities. It collaborates with industry and research partners, provides extensive open data, and supports innovation through its technology transfer and entrepreneurship initiatives.
image: https://www.tum.de/fileadmin/_processed_/a/1/csm_OG2_a211f33903.jpg
layout: provider
modified: '2026-12-20'
name: Technische Universität München
nav: Providers
network: true
overview: Technische Universität München is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, University, Research, Education, and Germany.
random_paper: 24
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 18.4
      score: 28.5
      weight: 0.15
    base: 14.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 14.3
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
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Technische Universität München Domain Security
  slug: technische-universit-t-m-nchen-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Technische Universität München Vulnerability Disclosure
  slug: technische-universit-t-m-nchen-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: technische-universit-t-m-nchen
tags:
- Company
- University
- Research
- Education
- Germany
website: https://www.tum.de
---
