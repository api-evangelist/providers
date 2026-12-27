---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Official Model Context Protocol server for the PRISM biomarker-analysis engine. Hosted Streamable HTTP at https://philongevity.com/mcp (6 tools — analyze_biomarkers, list_supported_biomarkers, quick_c
  name: Phi Longevity PRISM MCP Server
  slug: phi-longevity-prism-mcp-server
- description: A2A 1.0 agent (JSON-RPC at https://philongevity.com/a2a) with one skill — chronic-disease records consolidation and visit prep — described by an ES256-signed agent card at /.well-known/agent-card.json
  name: Phi Longevity PRISM A2A Agent
  slug: phi-longevity-prism-a2a-agent
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://philongevity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://philongevity.com/for-agents
- group: docs
  title: ''
  type: Documentation
  url: https://philongevity.com/for-agents
- group: start
  title: ''
  type: GettingStarted
  url: https://philongevity.com/for-agents
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Philongevity
- group: company
  title: ''
  type: Blog
  url: https://philongevity.com/blog
- group: operate
  title: ''
  type: FAQ
  url: https://philongevity.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://philongevity.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://philongevity.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://philongevity.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://philongevity.com/privacy
- group: auth
  href: https://artifacts.apis.io/philongevity-com/security/philongevity-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/philongevity-com-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://philongevity.com/trust
- group: agent
  href: https://artifacts.apis.io/philongevity-com/llms/philongevity-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/philongevity-com-llms.txt
- group: other
  href: https://artifacts.apis.io/philongevity-com/a2a/philongevity-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/philongevity-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/philongevity-com/mcp/philongevity-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/philongevity-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/philongevity-com/well-known/philongevity-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/philongevity-com-well-known.yml
- group: build
  href: https://artifacts.apis.io/philongevity-com/packages/philongevity-com-packages.yml
  title: ''
  type: Packages
  url: packages/philongevity-com-packages.yml
- group: design
  href: https://artifacts.apis.io/philongevity-com/conformance/philongevity-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/philongevity-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/philongevity-com/errors/philongevity-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/philongevity-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/philongevity-com/lifecycle/philongevity-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/philongevity-com-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/philongevity-com/authentication/philongevity-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/philongevity-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/philongevity-com/security/philongevity-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/philongevity-com-domain-security.yml
- group: start
  href: https://artifacts.apis.io/philongevity-com/sandbox/philongevity-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/philongevity-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/philongevity-com/conventions/philongevity-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/philongevity-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/philongevity-com/changelog/philongevity-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/philongevity-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/philongevity-com/components/philongevity-com-components.yml
  title: ''
  type: Components
  url: components/philongevity-com-components.yml
- group: agent
  href: https://artifacts.apis.io/philongevity-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/philongevity-com/plans/philongevity-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/philongevity-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/philongevity-com/rate-limits/philongevity-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/philongevity-com-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/philongevity-com/regulatory/philongevity-com-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/philongevity-com-regulatory-posture.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://philongevity.com/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://philongevity.com/trust
- group: other
  title: ''
  type: Subprocessors
  url: https://philongevity.com/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://philongevity.com/trust
- group: commercial
  href: https://artifacts.apis.io/philongevity-com/terms/philongevity-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/philongevity-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/philongevity-com/privacy/philongevity-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/philongevity-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/philongevity-com/eligibility/philongevity-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/philongevity-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/philongevity-com/ai-preferences/philongevity-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/philongevity-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/philongevity-com/data-license/philongevity-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/philongevity-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/philongevity/claude-plugin-prism
created: '2026-09-19'
description: 'Phi Longevity is a US health-data intelligence company whose PRISM engine consolidates a person''s lab reports, wearable data and clinical notes into one scored, guideline-cited health report, with condition tracks for type-2 diabetes, lupus, cancer survivorship and general wellness. Its public developer surface is agent-native rather than REST: an official MCP server (hosted Streamable HTTP endpoint plus an npm stdio package, six tools, no key required, synthetic or de-identified values only), a signed A2A 1.0 agent card with an AP2/x402 pay-per-use extension, an llms.txt, and a $4.99 USDC per-call paid report settled via x402 on Base. Real medical records are analyzed only inside the authenticated app under a Google Cloud HIPAA BAA — PHI never transits the agent surfaces.'
finops:
- has_sources: true
  method: derived
  name: Phi Longevity Finops
  primary_unit: ''
  service_category: ''
  slug: philongevity-com-finops
  template: true
image: https://philongevity.com/favicon.ico
layout: provider
mcp_servers:
- description: 'Phi Longevity ships an official MCP server for its PRISM biomarker-analysis engine in three deployments, all verified live on 2026-09-19 by anonymous POST initialize / tools/list: a hosted Streamable '
  name: Phi Longevity MCP Server
  slug: philongevity-com-mcp-yml
modified: '2026-09-19'
name: Phi Longevity
nav: Providers
network: true
overview: 'Phi Longevity is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Data, Lab Results, and Biomarkers.


  Phi Longevity''s developer surface includes documentation, getting-started guide, engineering blog, FAQ, pricing, signup flow, authentication, and 34 more developer resources.'
plans:
- name: Phi Longevity Plans Pricing
  plan_count: 3
  slug: philongevity-com-plans-pricing
- name: Phi Longevity Price Estimates
  plan_count: 0
  slug: philongevity-com-price-estimates
random_paper: 38
rate_limits:
- limit_count: 0
  name: Phi Longevity Rate Limits
  slug: philongevity-com-rate-limits
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 12.1
      score: 30.7
      weight: 0.15
    base: 40.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.4
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 43.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/philongevity-com/philongevity-com-2026-10-11T112532.png
security:
- kind: authentication
  name: Phi Longevity Authentication
  slug: philongevity-com-authentication
  summary_line: none · 4 schemes
- kind: domain-security
  name: Phi Longevity Domain Security
  slug: philongevity-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Phi Longevity Trust Center
  slug: philongevity-com-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: analyze-synthetic-panel-and-hand-off
  slug: philongevity-com-analyze-synthetic-panel
  url: https://artifacts.apis.io/philongevity-com/skills/philongevity-com-analyze-synthetic-panel.md
slug: philongevity-com
tags:
- Company
- Healthcare
- Health Data
- Lab Results
- Biomarkers
- Chronic Disease
- Longevity
- MCP
- A2A
- Agentic Payments
- x402
- Artificial Intelligence
website: https://philongevity.com/
---
