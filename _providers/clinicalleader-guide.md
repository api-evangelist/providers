---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Clinical Leader Guide Agentic Access
  operation_count: 8
  slug: clinicalleader-guide-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://bicycle.guide
  baseurl_source: declared
  description: Read-only REST control-plane API for the Bicycle Guide family's published-guide registry, taxonomy and capability spine (books x guides x KSAO elements x jobs), covering guides such as Clinical Leader
  name: Bicycle Guide Registry API
  slug: guide-registry-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/clinicalleader-guide/agentic-access/clinicalleader-guide-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clinicalleader-guide-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/clinicalleader-guide/plans/clinicalleader-guide-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clinicalleader-guide-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clinicalleader-guide/rules/clinicalleader-guide-rules.yml
  title: ''
  type: Spectral
  url: rules/clinicalleader-guide-rules.yml
- group: design
  href: https://artifacts.apis.io/clinicalleader-guide/vocabulary/clinicalleader-guide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clinicalleader-guide-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clinicalleader-guide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clinicalleader-guide/conventions/clinicalleader-guide-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clinicalleader-guide-conventions.yml
- group: design
  href: https://artifacts.apis.io/clinicalleader-guide/errors/clinicalleader-guide-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clinicalleader-guide-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clinicalleader-guide/conformance/clinicalleader-guide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clinicalleader-guide-conformance.yml
- group: other
  href: https://artifacts.apis.io/clinicalleader-guide/overlays/clinicalleader-guide-registry-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clinicalleader-guide-registry-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clinicalleader-guide/llms/clinicalleader-guide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clinicalleader-guide-llms.txt
- group: build
  href: https://artifacts.apis.io/clinicalleader-guide/mcp/clinicalleader-guide-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clinicalleader-guide-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/clinicalleader-guide/mcp/clinicalleader-guide-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clinicalleader-guide-mcp.yml
- group: other
  href: https://artifacts.apis.io/clinicalleader-guide/hosts/clinicalleader-guide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clinicalleader-guide-hosts.yml
- group: other
  href: https://artifacts.apis.io/clinicalleader-guide/vendors/clinicalleader-guide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clinicalleader-guide-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://clinicalleader.guide/llms.txt
- group: auth
  href: https://artifacts.apis.io/clinicalleader-guide/authentication/clinicalleader-guide-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clinicalleader-guide-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clinicalleader-guide/security/clinicalleader-guide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clinicalleader-guide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clinicalleader.guide/
- group: docs
  title: ''
  type: Documentation
  url: https://clinicalleader.guide/guides
- group: operate
  title: ''
  type: Support
  url: https://clinicalleader.guide/help
- group: company
  title: ''
  type: Blog
  url: https://clinicalleader.guide/magazine
- group: company
  title: ''
  type: About
  url: https://clinicalleader.guide/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clinicalleader.guide/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clinicalleader.guide/privacy
- group: commercial
  href: https://artifacts.apis.io/clinicalleader-guide/terms/clinicalleader-guide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clinicalleader-guide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clinicalleader-guide/privacy/clinicalleader-guide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clinicalleader-guide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clinicalleader-guide/eligibility/clinicalleader-guide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clinicalleader-guide-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clinicalleader-guide/data-license/clinicalleader-guide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clinicalleader-guide-data-license.yml
created: '2026-11-04'
description: Clinical Leader Guide (clinicalleader.guide) is a Bicycle LLC brand in the Bicycle Guide family that publishes plain-language guides on clinical leadership, built from a field's published literature and cited per claim. Its guides cover clinical quality and patient safety as leadership problems - checklists, hand-offs, culture and the standing to stop the line - and set out where source books disagree (published in its free magazine, The Seam). Reading the free tier is open; buying a guide or membership unlocks a paid playbook layer and EPUB/PDF downloads. Surfaced via the MCP registry harvest.
image: https://clinicalleader.guide/opengraph-image-1oy18k?29435694197f5727
layout: provider
mcp_servers:
- description: Official remote MCP server advertised in https://clinicalleader.guide/llms.txt and /.well-known/mcp.json. Read-only access to the Bicycle Guide registry, taxonomy, capability spine, conditions and Ans
  name: Bicycle Guide Registry MCP Server (Clinical Leader Guide)
  slug: bicycle-guide-registry-mcp-server-clinical-leader-guide
modified: '2026-11-04'
name: Clinical Leader Guide
nav: Providers
network: true
overview: 'Clinical Leader Guide publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Bicycle Guide Registry API. Tagged areas include Company, Clinical Leadership, Patient Safety, Healthcare, and Leadership.


  The Clinical Leader Guide catalog on APIs.io includes 1 Spectral governance ruleset.


  Clinical Leader Guide''s developer surface includes API reference, authentication, documentation, support, engineering blog, and 23 more developer resources.'
plans:
- name: Clinical Leader Guide Plans Pricing
  plan_count: 3
  slug: clinicalleader-guide-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Clinical Leader Guide Rate Limits
  slug: clinicalleader-guide-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Clinical Leader Guide API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: clinicalleader-guide-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    base: 39.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.84
  coverage:
    artifact_dirs: 28
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 28.5
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 39.8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Clinical Leader Guide Authentication
  slug: clinicalleader-guide-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Clinical Leader Guide Domain Security
  slug: clinicalleader-guide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: clinicalleader-guide-explore-capabilities
  slug: clinicalleader-guide-explore-capabilities
  url: https://artifacts.apis.io/clinicalleader-guide/skills/clinicalleader-guide-explore-capabilities.md
- name: clinicalleader-guide-find-a-guide
  slug: clinicalleader-guide-find-a-guide
  url: https://artifacts.apis.io/clinicalleader-guide/skills/clinicalleader-guide-find-a-guide.md
slug: clinicalleader-guide
tags:
- Company
- Clinical Leadership
- Patient Safety
- Healthcare
- Leadership
- Guides
- Publishing
- Education
website: https://clinicalleader.guide/
---
