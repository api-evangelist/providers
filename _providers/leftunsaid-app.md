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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Left Unsaid Agentic Access
  operation_count: 1
  slug: leftunsaid-app-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://leftunsaid.app
  baseurl_source: declared
  description: The Site Info API from Left Unsaid, for site info.
  name: Left Unsaid Site Info API
  slug: leftunsaid-app-site-info-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/leftunsaid-app/agentic-access/leftunsaid-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leftunsaid-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/leftunsaid-app/rules/leftunsaid-app-rules.yml
  title: ''
  type: Spectral
  url: rules/leftunsaid-app-rules.yml
- group: agent
  href: https://artifacts.apis.io/leftunsaid-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leftunsaid-app/conformance/leftunsaid-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leftunsaid-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leftunsaid-app/llms/leftunsaid-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leftunsaid-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/leftunsaid-app/well-known/leftunsaid-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leftunsaid-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/leftunsaid-app/hosts/leftunsaid-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leftunsaid-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/leftunsaid-app/vendors/leftunsaid-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leftunsaid-app-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://leftunsaid.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/leftunsaid-app/security/leftunsaid-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leftunsaid-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leftunsaid.app/
- group: docs
  title: ''
  type: Documentation
  url: https://leftunsaid.app/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leftunsaid.app/#/privacy
created: '2026-11-29'
description: Left Unsaid is an 18+ anonymous community platform that enables users to share honest thoughts, experiences, and conversations they choose. The service provides a safe space for adult users to discuss topics freely, with features like groups, rules, and privacy controls. It emphasizes anonymity and community-driven content, fostering open dialogue among adults.
layout: provider
modified: '2026-11-29'
name: Left Unsaid
nav: Providers
network: true
overview: 'Left Unsaid publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Site Info API. Tagged areas include Community, Anonymous, Adult, Discussions, and Platform.


  The Left Unsaid catalog on APIs.io includes 1 Spectral governance ruleset.


  Left Unsaid''s developer surface includes API reference, documentation, and 11 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Left Unsaid API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: leftunsaid-app-rules
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 25.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.19
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.7
    contract_governance: 18.2
    contract_quality: 44.0
    developer_ergonomics: 18.0
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/leftunsaid-app/leftunsaid-app-2026-12-08T224255.png
security:
- kind: domain-security
  name: Left Unsaid Domain Security
  slug: leftunsaid-app-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: get-site-info
  slug: leftunsaid-app-get-site-info
  url: https://artifacts.apis.io/leftunsaid-app/skills/leftunsaid-app-get-site-info.md
slug: leftunsaid-app
tags:
- Community
- Anonymous
- Adult
- Discussions
- Platform
website: https://leftunsaid.app/
---
