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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenAgreements Agentic Access
  operation_count: 3
  slug: openagreements-org-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://openagreements.org
  baseurl_source: declared
  description: The Llms.txt API from OpenAgreements — 1 operation(s) for llms.txt.
  name: OpenAgreements Llms.txt API
  slug: openagreements-org-llms-txt-api
- baseURL: https://openagreements.org
  baseurl_source: declared
  description: The Surveys API from OpenAgreements — 1 operation(s) for surveys.
  name: OpenAgreements Surveys API
  slug: openagreements-org-surveys-api
- baseURL: https://openagreements.org
  baseurl_source: declared
  description: The .well Known API from OpenAgreements — 1 operation(s) for .well known.
  name: OpenAgreements .well Known API
  slug: openagreements-org-well-known-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/openagreements-org/agentic-access/openagreements-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openagreements-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/openagreements-org/rules/openagreements-org-rules.yml
  title: ''
  type: Spectral
  url: rules/openagreements-org-rules.yml
- group: auth
  href: https://artifacts.apis.io/openagreements-org/security/openagreements-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/openagreements-org-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/openagreements-org/errors/openagreements-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openagreements-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openagreements-org/conformance/openagreements-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openagreements-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openagreements-org/llms/openagreements-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openagreements-org-llms.txt
- group: other
  href: https://artifacts.apis.io/openagreements-org/a2a/openagreements-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/openagreements-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/openagreements-org/mcp/openagreements-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openagreements-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/openagreements-org/well-known/openagreements-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openagreements-org-security.txt
- group: agent
  href: https://artifacts.apis.io/openagreements-org/well-known/openagreements-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openagreements-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/openagreements-org/hosts/openagreements-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openagreements-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/openagreements-org/vendors/openagreements-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openagreements-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openagreements.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openagreements.org/privacy
- group: auth
  href: https://artifacts.apis.io/openagreements-org/security/openagreements-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openagreements-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openagreements-org/security/openagreements-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openagreements-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openagreements.org/
created: '2026-11-19'
description: OpenAgreements provides a free legal reference library offering practice guides, contract templates, and checklists for various legal workflows. It publishes state‑by‑state practice guides and openly licensed agreement templates, covering topics such as non‑compete, privacy, invention assignment, stay‑or‑pay, wage‑and‑hour, and expense reimbursement. The content is curated by a community of legal professionals and is licensed under CC BY 4.0, allowing reuse with attribution. OpenAgreements aims to make legal resources accessible and reusable for individuals and organizations.
image: https://openagreements.org/brand/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at openagreements.org.
  name: OpenAgreements MCP Server
  slug: openagreements-org-mcp-yml
modified: '2026-11-19'
name: OpenAgreements
nav: Providers
network: true
overview: 'OpenAgreements publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Llms.txt API, Surveys API, and .well Known API. Tagged areas include Legal, Open Source, Templates, Practice Guides, and Free.


  The OpenAgreements catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: OpenAgreements API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: openagreements-org-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 31.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.49
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 51.6
    developer_ergonomics: 0.0
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: OpenAgreements Domain Security
  slug: openagreements-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenAgreements Vulnerability Disclosure
  slug: openagreements-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: openagreements-org
tags:
- Legal
- Open Source
- Templates
- Practice Guides
- Free
website: https://openagreements.org/
---
