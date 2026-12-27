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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Free IP check service providing residential or datacenter IP verification and AI platform eligibility.
  name: IP Judge API
  slug: ip-judge-api
- description: 'IP Judge API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: IP Judge API
  slug: ipjudge-org-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/ipjudge-org/rules/ipjudge-org-rules.yml
  title: ''
  type: Spectral
  url: rules/ipjudge-org-rules.yml
- group: design
  href: https://artifacts.apis.io/ipjudge-org/vocabulary/ipjudge-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ipjudge-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ipjudge-org/conformance/ipjudge-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ipjudge-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ipjudge-org/llms/ipjudge-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipjudge-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/ipjudge-org/mcp/ipjudge-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ipjudge-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/ipjudge-org/hosts/ipjudge-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipjudge-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipjudge-org/vendors/ipjudge-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipjudge-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ipjudge.org/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://ipjudge.org/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ipjudge.org/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://ipjudge.org/guides/
- group: auth
  href: https://artifacts.apis.io/ipjudge-org/security/ipjudge-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipjudge-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipjudge.org/
coverage:
  checked: '2026-11-12'
  detail: Documentation is public but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://ipjudge.org/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: 'Free IP check: residential or datacenter, native or broadcast, blocklists, and whether ChatGPT, Claude and Gemini will accept it, by each platform’s official region list. Every verdict shows its evidence.'
image: https://ipjudge.org/static/og/home.jpg?v=107
layout: provider
mcp_servers:
- description: Remote MCP server at ipjudge.org.
  name: IP Judge MCP Server
  slug: ipjudge-org-mcp-yml
modified: '2026-11-12'
name: IP Judge
nav: Providers
network: true
overview: 'IP Judge is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IP, Check, Artificial Intelligence, and Privacy.


  The IP Judge catalog on APIs.io includes 1 Spectral governance ruleset.


  IP Judge''s developer surface includes documentation and 12 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: IP Judge API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: ipjudge-org-rules
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 19.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.99
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 14.3
  previous_composite: 19.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ipjudge-org/ipjudge-org-2026-12-08T221213.png
security:
- kind: domain-security
  name: IP Judge Domain Security
  slug: ipjudge-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ipjudge-org
tags:
- Company
- IP
- Check
- Artificial Intelligence
- Privacy
website: https://ipjudge.org/
---
