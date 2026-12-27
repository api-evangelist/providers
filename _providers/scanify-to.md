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
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: verified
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
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Scanify Agentic Access
  operation_count: 2
  slug: scanify-to-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://scanify.to/api/v1
  baseurl_source: declared
  description: Judge a link or a domain
  name: Scanify Checks API
  slug: scanify-to-checks-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/scanify-to/data-model/scanify-to-data-model.yml
  title: ''
  type: DataModel
  url: data-model/scanify-to-data-model.yml
- group: agent
  href: https://artifacts.apis.io/scanify-to/agentic-access/scanify-to-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/scanify-to-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/scanify-to/plans/scanify-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scanify-to-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/scanify-to/rules/scanify-to-rules.yml
  title: ''
  type: Spectral
  url: rules/scanify-to-rules.yml
- group: design
  href: https://artifacts.apis.io/scanify-to/vocabulary/scanify-to-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/scanify-to-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/scanify-to/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/scanify-to/errors/scanify-to-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/scanify-to-problem-types.yml
- group: design
  href: https://artifacts.apis.io/scanify-to/conformance/scanify-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/scanify-to-conformance.yml
- group: agent
  href: https://artifacts.apis.io/scanify-to/llms/scanify-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scanify-to-llms.txt
- group: agent
  href: https://artifacts.apis.io/scanify-to/mcp/scanify-to-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scanify-to-mcp.yml
- group: agent
  href: https://artifacts.apis.io/scanify-to/well-known/scanify-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scanify-to-well-known.yml
- group: other
  href: https://artifacts.apis.io/scanify-to/hosts/scanify-to-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scanify-to-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://scanify.to/press
- group: start
  title: ''
  type: Login
  url: https://scanify.to/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/techkar1m
- group: company
  title: ''
  type: Blog
  url: https://scanify.to/blog
- group: auth
  href: https://artifacts.apis.io/scanify-to/security/scanify-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scanify-to-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scanify.to
- group: docs
  title: ''
  type: Documentation
  url: https://scanify.to/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scanify.to/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scanify.to/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://scanify.to/pricing
created: '2026-12-19'
description: Scanify provides a free URL scanning service that checks links for phishing, malware, and other security threats. Users can submit a URL and receive an instant verdict without needing to sign up. The platform focuses on quick, reliable link safety assessments for individuals and organizations.
image: https://scanify.to/og-image.png?v=crew-202612
json_schemas:
- name: CheckRequest
  property_count: 0
  slug: scanify-to-check-request
- name: CheckResult
  property_count: 0
  slug: scanify-to-check-result
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.scanify.to.
  name: Scanify MCP Server
  slug: scanify-to-mcp-yml
modified: '2026-12-19'
name: Scanify
nav: Providers
network: true
overview: 'Scanify publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Checks API. Tagged areas include URL-Scanning, Security, Malware Detection, and Phishing Protection.


  The Scanify catalog on APIs.io includes 1 Spectral governance ruleset.


  Scanify''s developer surface includes engineering blog, documentation, pricing, and 19 more developer resources.'
plans:
- name: Scanify Plans Pricing
  plan_count: 4
  slug: scanify-to-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Scanify API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: scanify-to-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.95
  coverage:
    artifact_dirs: 19
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 13.4
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Scanify Domain Security
  slug: scanify-to-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: scanify-to-check-url
  slug: scanify-to-check-url
  url: https://artifacts.apis.io/scanify-to/skills/scanify-to-check-url.md
slug: scanify-to
tags:
- URL-Scanning
- Security
- Malware Detection
- Phishing Protection
website: https://scanify.to
---
