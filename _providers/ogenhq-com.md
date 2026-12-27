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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: Ogen Agentic Access
  operation_count: 15
  slug: ogenhq-com-agentic-access
  summary_line: 15 operations · 13 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://ogenhq.com
  baseurl_source: declared
  description: The Rest API from Ogen — 15 operation(s) for rest.
  name: Ogen Rest API
  slug: ogenhq-com-rest-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/ogenhq-com/agentic-access/ogenhq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ogenhq-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ogenhq-com/rules/ogenhq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ogenhq-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/ogenhq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/ogenhq-com/authentication/ogenhq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ogenhq-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ogenhq-com/errors/ogenhq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ogenhq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ogenhq-com/conformance/ogenhq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ogenhq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ogenhq-com/llms/ogenhq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ogenhq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ogenhq-com/well-known/ogenhq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ogenhq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ogenhq-com/hosts/ogenhq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ogenhq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ogenhq-com/vendors/ogenhq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ogenhq-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://ogenhq.com/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/ogenhq-com/security/ogenhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ogenhq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ogenhq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ogenhq.com/docs/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ogenhq.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ogenhq.com/terms.html
- group: operate
  title: ''
  type: StatusPage
  url: https://ogenhq.com/status.html
created: '2026-11-19'
description: Ogen provides a platform that lets AI agents act on live business data with human oversight. It replaces stale memory with real‑time facts from systems like Salesforce, HubSpot, databases, or spreadsheets. When data conflicts, Ogen pauses the action and routes it to a designated person for decision, keeping a full audit trail. The service integrates with Claude, Cursor and other agent frameworks via a simple URL and sign‑in, requiring no code.
image: https://ogenhq.com/og.png
layout: provider
modified: '2026-11-19'
name: Ogen
nav: Providers
network: true
overview: 'Ogen publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Rest API. Tagged areas include Artificial Intelligence, Automation, Workflows, Compliance, and Data Integration.


  The Ogen catalog on APIs.io includes 1 Spectral governance ruleset.


  Ogen''s developer surface includes authentication, API reference, documentation, and 14 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Ogen API Rules
  rule_count: 40
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 7
  slug: ogenhq-com-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.22
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 34.2
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ogen Authentication
  slug: ogenhq-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ogen Domain Security
  slug: ogenhq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: ogenhq-com-getting-started
  url: https://artifacts.apis.io/ogenhq-com/skills/ogenhq-com-getting-started.md
slug: ogenhq-com
tags:
- Artificial Intelligence
- Automation
- Workflows
- Compliance
- Data Integration
website: https://ogenhq.com/
---
