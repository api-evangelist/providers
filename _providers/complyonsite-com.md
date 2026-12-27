---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ComplyOnSite Agentic Access
  operation_count: 1
  slug: complyonsite-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: 'Anonymous, read-only remote MCP server (Streamable HTTP) for AI assistants, with 11 tools covering UK waste (EWC) codes, waste paperwork, hand-arm vibration and noise exposure, first aid requirements '
  name: ComplyOnSite MCP Server
  slug: mcp-server
- baseURL: https://complyonsite.com
  baseurl_source: declared
  description: The Digital Waste Tracking Check API from ComplyOnSite — 1 operation(s) for digital waste tracking check.
  name: ComplyOnSite Digital Waste Tracking Check API
  slug: complyonsite-com-digital-waste-tracking-check-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/complyonsite-com/capabilities/complyonsite-com-capability-edges.yml
  title: ComplyOnSite Business Capability Map
  type: CapabilityMap
  url: capabilities/complyonsite-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/complyonsite-com/agentic-access/complyonsite-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/complyonsite-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/complyonsite-com/rate-limits/complyonsite-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/complyonsite-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/complyonsite-com/plans/complyonsite-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/complyonsite-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/complyonsite-com/rules/complyonsite-com-rules.yml
  title: ''
  type: Spectral
  url: rules/complyonsite-com-rules.yml
- group: design
  href: https://artifacts.apis.io/complyonsite-com/json-ld/complyonsite-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/complyonsite-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/complyonsite-com/vocabulary/complyonsite-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/complyonsite-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/complyonsite-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/complyonsite-com/data-model/complyonsite-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/complyonsite-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/complyonsite-com/changelog/complyonsite-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/complyonsite-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/complyonsite-com/conventions/complyonsite-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/complyonsite-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/complyonsite-com/authentication/complyonsite-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/complyonsite-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/complyonsite-com/lifecycle/complyonsite-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/complyonsite-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/complyonsite-com/errors/complyonsite-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/complyonsite-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/complyonsite-com/conformance/complyonsite-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/complyonsite-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/complyonsite-com/overlays/complyonsite-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/complyonsite-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/complyonsite-com/llms/complyonsite-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/complyonsite-com-llms.txt
- group: build
  href: https://artifacts.apis.io/complyonsite-com/mcp/complyonsite-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/complyonsite-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/complyonsite-com/mcp/complyonsite-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/complyonsite-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/complyonsite-com/hosts/complyonsite-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/complyonsite-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/complyonsite-com/vendors/complyonsite-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/complyonsite-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/complyonsite-com/packages/complyonsite-com-packages.yml
  title: ''
  type: SDKs
  url: packages/complyonsite-com-packages.yml
- group: build
  href: https://artifacts.apis.io/complyonsite-com/packages/complyonsite-com-packages.yml
  title: ''
  type: Packages
  url: packages/complyonsite-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.featurebase.app/en/articles/6403913-getting-started-with-the-featurebase-api
- group: auth
  href: https://artifacts.apis.io/complyonsite-com/security/complyonsite-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complyonsite-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://complyonsite.com/
- group: docs
  title: ''
  type: Documentation
  url: https://complyonsite.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/complyonsite
- group: commercial
  title: ''
  type: Pricing
  url: https://complyonsite.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://complyonsite.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://complyonsite.featurebase.app/en/help
- group: other
  title: ''
  type: Feedback
  url: https://complyonsite.featurebase.app
- group: operate
  title: ''
  type: ChangeLog
  url: https://complyonsite.featurebase.app/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://complyonsite.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://complyonsite.com/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://complyonsite.com/legal/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://complyonsite.com/trust
- group: agent
  title: ''
  type: LLMsTxt
  url: https://complyonsite.com/llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/complyonsite
- group: other
  title: ''
  type: X
  url: https://x.com/ComplyOnSite
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@complyonsite
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/ComplyOnSite
- group: commercial
  href: https://artifacts.apis.io/complyonsite-com/terms/complyonsite-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/complyonsite-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/complyonsite-com/privacy/complyonsite-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/complyonsite-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/complyonsite-com/eligibility/complyonsite-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/complyonsite-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/complyonsite-com/data-license/complyonsite-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/complyonsite-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/complyonsite/plugins
created: '2026-11-04'
description: ComplyOnSite provides practical tools for UK construction health, safety and environmental work. Its web apps build and check RAMS (risk assessments and method statements), fill in and sign waste transfer notes and hazardous waste consignment notes, prepare Defra Receipt of Waste reports, keep a site diary and QR sign-in register, produce COSHH assessments and work out HAVS (hand-arm vibration) and noise exposure, with most tools free. For developers it publishes free, no-account documentation for a read-only MCP server (11 tools covering waste codes, vibration and noise exposure, first aid, waste paperwork and construction data) and open datasets on Hugging Face, GitHub, Zenodo and npm.
image: https://complyonsite.com/og/rams-waste-notes-and-site-records-for-uk-construction.png
json_schemas:
- name: DwtBlocked
  property_count: 5
  slug: complyonsite-com-dwt-blocked
- name: DwtImproved
  property_count: 7
  slug: complyonsite-com-dwt-improved
- name: DwtReady
  property_count: 6
  slug: complyonsite-com-dwt-ready
- name: DwtUnsupported
  property_count: 2
  slug: complyonsite-com-dwt-unsupported
jsonld:
- class_count: 7
  name: Complyonsite Com Context
  property_count: 17
  slug: complyonsite-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.complyonsite.com over streamable HTTP; 11 tools listed.
  name: ComplyOnSite MCP Server
  slug: com-complyonsite-tools
modified: '2026-11-04'
name: ComplyOnSite
nav: Providers
network: true
overview: 'ComplyOnSite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Digital Waste Tracking Check API, and 1 more. Tagged areas include Company, Construction, Health and Safety, Environmental Compliance, and Waste Management.


  The ComplyOnSite catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ComplyOnSite''s developer surface includes changelog, authentication, getting-started guide, documentation, pricing, support, YouTube channel, and 40 more developer resources.'
plans:
- name: ComplyOnSite Plans Pricing
  plan_count: 3
  slug: complyonsite-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: ComplyOnSite Rate Limits
  slug: complyonsite-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: ComplyOnSite API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: complyonsite-com-rules
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 13.3
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.92
  coverage:
    artifact_dirs: 34
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 67.5
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: first-party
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
    regime: Government & Public Sector
    regime_id: government
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ComplyOnSite Authentication
  slug: complyonsite-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ComplyOnSite Domain Security
  slug: complyonsite-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: check-receipt-of-waste-workbook
  slug: complyonsite-com-check-receipt-of-waste-workbook
  url: https://artifacts.apis.io/complyonsite-com/skills/complyonsite-com-check-receipt-of-waste-workbook.md
slug: complyonsite-com
tags:
- Company
- Construction
- Health and Safety
- Environmental Compliance
- Waste Management
- RAMS
- MCP
- Open Data
website: https://complyonsite.com/
---
