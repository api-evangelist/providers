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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 6.7
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/babyname-guide/rules/babyname-guide-rules.yml
  title: ''
  type: Spectral
  url: rules/babyname-guide-rules.yml
- group: design
  href: https://artifacts.apis.io/babyname-guide/vocabulary/babyname-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/babyname-guide-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/babyname-guide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/babyname-guide/errors/babyname-guide-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/babyname-guide-problem-types.yml
- group: design
  href: https://artifacts.apis.io/babyname-guide/conformance/babyname-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/babyname-guide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/babyname-guide/llms/babyname-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/babyname-guide-llms.txt
- group: build
  href: https://artifacts.apis.io/babyname-guide/mcp/babyname-guide-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/babyname-guide-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/babyname-guide/mcp/babyname-guide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/babyname-guide-mcp.yml
- group: other
  href: https://artifacts.apis.io/babyname-guide/hosts/babyname-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/babyname-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/babyname-guide/vendors/babyname-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/babyname-guide-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://babyname.guide/llms.txt
- group: auth
  href: https://artifacts.apis.io/babyname-guide/security/babyname-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/babyname-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://babyname.guide/
- group: docs
  title: ''
  type: Documentation
  url: https://babyname.guide/guides
- group: operate
  title: ''
  type: Support
  url: https://babyname.guide/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://babyname.guide/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://babyname.guide/privacy
- group: start
  title: ''
  type: SignUp
  url: https://babyname.guide/account
- group: commercial
  href: https://artifacts.apis.io/babyname-guide/terms/babyname-guide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/babyname-guide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/babyname-guide/privacy/babyname-guide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/babyname-guide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/babyname-guide/eligibility/babyname-guide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/babyname-guide-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/babyname-guide/data-license/babyname-guide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/babyname-guide-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: OpenAPI spec at https://babyname.guide/openapi.json belongs to bicycle.guide, not babyname.guide, so no contract found.
  evidence:
  - status: 200
    url: https://babyname.guide/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-02'
description: 'Naming is one decision you make once, under pressure, with everyone offering an opinion. This is the travel‑guide version: we read the research on how names actually land, the traditions behind them, and what parents wish they had known — honest about where the evidence is thin, and made to leave you confident rather than second‑guessing.'
image: https://babyname.guide/opengraph-image-1oy18k?29435694197f5727
layout: provider
mcp_servers:
- description: Remote MCP server at babyname.guide.
  name: Baby Name Guide MCP Server
  slug: babyname-guide-mcp-yml
modified: '2026-11-02'
name: Baby Name Guide
nav: Providers
network: true
overview: 'Baby Name Guide publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Baby Names, Parenting, guide, Research, and Naming.


  The Baby Name Guide catalog on APIs.io includes 1 Spectral governance ruleset.


  Baby Name Guide''s developer surface includes API reference, documentation, support, signup flow, and 18 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Baby Name Guide API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: babyname-guide-rules
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 17.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.15
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.6
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Baby Name Guide Domain Security
  slug: babyname-guide-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: list-guides
  slug: babyname-guide-list-guides
  url: https://artifacts.apis.io/babyname-guide/skills/babyname-guide-list-guides.md
slug: babyname-guide
tags:
- Baby Names
- Parenting
- guide
- Research
- Naming
website: https://babyname.guide/
---
