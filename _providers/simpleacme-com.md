---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 6.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SimpleACME Agentic Access
  operation_count: 1
  slug: simpleacme-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Authenticated delegated ACME TXT updates.
  name: SimpleACME DNS Update API
  slug: dns-update
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/simpleacme-com/agentic-access/simpleacme-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/simpleacme-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/simpleacme-com/rules/simpleacme-com-rules.yml
  title: ''
  type: Spectral
  url: rules/simpleacme-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/simpleacme-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/simpleacme-com/errors/simpleacme-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/simpleacme-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/simpleacme-com/conformance/simpleacme-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/simpleacme-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/simpleacme-com/llms/simpleacme-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/simpleacme-com-llms.txt
- group: other
  href: https://artifacts.apis.io/simpleacme-com/hosts/simpleacme-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/simpleacme-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://simpleacme.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://simpleacme.com/privacy
- group: start
  title: ''
  type: Login
  url: https://simpleacme.com/panel/login
- group: company
  title: ''
  type: Blog
  url: https://simpleacme.com/blog
- group: auth
  href: https://artifacts.apis.io/simpleacme-com/authentication/simpleacme-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/simpleacme-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/simpleacme-com/security/simpleacme-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simpleacme-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://simpleacme.com/
- group: docs
  title: ''
  type: Documentation
  url: https://simpleacme.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://simpleacme.com/openapi.json
created: '2026-11-12'
description: SimpleACME provides a delegated ACME DNS-01 TXT update service, allowing automated certificate validation via a permanent CNAME without needing a DNS-provider API. It supports wildcard certificates, private services, and integrates with existing ACME clients. The service automates DNS-01 challenges, simplifying TLS certificate issuance for developers and operators.
image: https://simpleacme.com/social-card.png
layout: provider
modified: '2026-11-12'
name: SimpleACME
nav: Providers
network: true
overview: 'SimpleACME is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Certificates, DNS‑01, Wildcard, ACME, and Integration.


  The SimpleACME catalog on APIs.io includes 1 Spectral governance ruleset.


  SimpleACME''s developer surface includes engineering blog, authentication, documentation, API reference, and 12 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: SimpleACME API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: simpleacme-com-rules
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 21.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.83
  coverage:
    artifact_dirs: 18
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 36.5
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SimpleACME Authentication
  slug: simpleacme-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: SimpleACME Domain Security
  slug: simpleacme-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: update-acme-dns-txt
  slug: simpleacme-com-update
  url: https://artifacts.apis.io/simpleacme-com/skills/simpleacme-com-update.md
slug: simpleacme-com
tags:
- Certificates
- DNS‑01
- Wildcard
- ACME
- Integration
website: https://simpleacme.com/
---
