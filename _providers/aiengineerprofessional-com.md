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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public read-only REST twins for the EngineerPro engineering library and tools catalog.
  name: EngineerPro API
  slug: engineerpro-api
- baseURL: https://api.aiengineerprofessional.com
  baseurl_source: declared
  conformant_ops: 0
  description: Public read-only REST twins for the EngineerPro engineering library (118 books) and software-engineering tools catalog. The same data is available over MCP at https://api.aiengineerprofessional.com/ap
  name: EngineerPro — library & tools API API
  slug: engineerpro-library-tools-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/aiengineerprofessional-com/rules/aiengineerprofessional-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aiengineerprofessional-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aiengineerprofessional-com/vocabulary/aiengineerprofessional-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aiengineerprofessional-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aiengineerprofessional-com/errors/aiengineerprofessional-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aiengineerprofessional-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aiengineerprofessional-com/conformance/aiengineerprofessional-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiengineerprofessional-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aiengineerprofessional-com/llms/aiengineerprofessional-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiengineerprofessional-com-llms.txt
- group: build
  href: https://artifacts.apis.io/aiengineerprofessional-com/mcp/aiengineerprofessional-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/aiengineerprofessional-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aiengineerprofessional-com/mcp/aiengineerprofessional-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aiengineerprofessional-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/aiengineerprofessional-com/hosts/aiengineerprofessional-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiengineerprofessional-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiengineerprofessional-com/vendors/aiengineerprofessional-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiengineerprofessional-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://aiengineerprofessional.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/aiengineerprofessional-com/security/aiengineerprofessional-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiengineerprofessional-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiengineerprofessional.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aiengineerprofessional.com/guides
- group: operate
  title: ''
  type: Support
  url: https://aiengineerprofessional.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiengineerprofessional.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiengineerprofessional.com/terms
- group: company
  title: ''
  type: About
  url: https://aiengineerprofessional.com/about
- group: commercial
  href: https://artifacts.apis.io/aiengineerprofessional-com/terms/aiengineerprofessional-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aiengineerprofessional-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aiengineerprofessional-com/privacy/aiengineerprofessional-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aiengineerprofessional-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aiengineerprofessional-com/eligibility/aiengineerprofessional-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aiengineerprofessional-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aiengineerprofessional-com/data-license/aiengineerprofessional-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aiengineerprofessional-com-data-license.yml
created: '2026-10-29'
description: AI Engineer Professional is a knowledge platform offering guides, books, and resources for AI engineering, data science, and business strategy. It provides curated content, practical tutorials, and community-driven insights to help professionals build, scale, and lead AI-driven initiatives across organizations. The platform emphasizes research-backed guidance, transparent discussion of differing viewpoints, and actionable advice for developing AI systems that ship.
image: https://aiengineerprofessional.com/opengraph-image-1oy18k?29435694197f5727
layout: provider
mcp_servers:
- description: Remote MCP server at aiengineerprofessional.com.
  name: aiengineerprofessional-com MCP Server
  slug: aiengineerprofessional-com-mcp-yml
modified: '2026-10-29'
name: aiengineerprofessional-com
nav: Providers
network: true
overview: 'aiengineerprofessional-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including EngineerPro — library & tools API API, and 1 more. Tagged areas include Company, Artificial Intelligence, Engineering, Guides, and Knowledge.


  The aiengineerprofessional-com catalog on APIs.io includes 1 Spectral governance ruleset.


  aiengineerprofessional-com''s developer surface includes API reference, documentation, support, and 18 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: aiengineerprofessional-com API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: aiengineerprofessional-com-rules
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 29.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.91
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 50.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aiengineerprofessional-com/aiengineerprofessional-com-2026-11-03T120504.png
security:
- kind: domain-security
  name: aiengineerprofessional-com Domain Security
  slug: aiengineerprofessional-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiengineerprofessional-com
tags:
- Company
- Artificial Intelligence
- Engineering
- Guides
- Knowledge
website: https://aiengineerprofessional.com/
---
