---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Sedric AI Agentic Access
  operation_count: 21
  slug: sedric-ai-agentic-access
  summary_line: 21 operations · 12 acting
api_count: 2
apis:
- description: 'Read-only remote MCP server that lets Claude, ChatGPT and other AI assistants query a customer''s Sedric compliance data with the user''s own Sedric permissions; the help center documents tools to list '
  name: Sedric Insights MCP
  slug: sedric-insights-mcp
- baseURL: https://api.sedric.ai
  baseurl_source: declared
  description: The Communication Compliance API from Sedric AI, for communication compliance.
  name: Sedric AI Communication Compliance API
  slug: sedric-ai-communication-compliance-api
- baseURL: https://api.sedric.ai
  baseurl_source: declared
  description: The Marketing Compliance API from Sedric AI, for marketing compliance.
  name: Sedric AI Marketing Compliance API
  slug: sedric-ai-marketing-compliance-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/sedric-ai/agentic-access/sedric-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sedric-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sedric-ai/rules/sedric-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sedric-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/sedric-ai/vocabulary/sedric-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sedric-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sedric-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/sedric-ai/changelog/sedric-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sedric-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/sedric-ai/conventions/sedric-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sedric-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sedric.ai/
- group: auth
  href: https://artifacts.apis.io/sedric-ai/authentication/sedric-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sedric-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/sedric-ai/lifecycle/sedric-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sedric-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sedric-ai/lifecycle/sedric-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sedric-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sedric-ai/errors/sedric-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sedric-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sedric-ai/conformance/sedric-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sedric-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/sedric-ai/overlays/sedric-ai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sedric-ai-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sedric-ai/llms/sedric-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sedric-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/sedric-ai/mcp/sedric-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/sedric-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/sedric-ai/mcp/sedric-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sedric-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/sedric-ai/well-known/sedric-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sedric-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/sedric-ai/well-known/sedric-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sedric-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sedric-ai/hosts/sedric-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sedric-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/sedric-ai/integrations/sedric-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sedric-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sedric-ai/vendors/sedric-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sedric-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sedric-ai/security/sedric-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sedric-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sedric-ai/security/sedric-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sedric-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sedric.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sedric.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sedric.ai/
- group: operate
  title: ''
  type: Support
  url: https://help.sedric.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://www.sedric.ai/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.sedric.ai/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sedric.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sedric.ai/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sedric.ai/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.sedric.ai/platforms/security
- group: operate
  title: ''
  type: Contact
  url: https://www.sedric.ai/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sedric-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/SedricAI
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@hisedric
- group: company
  title: ''
  type: Careers
  url: https://www.comeet.com/jobs/sedric/0A.00F
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/18938433/UVXknv4S
created: '2026-12-21'
description: Sedric (Sedric AI) builds compliance AI for regulated financial services, replacing manual reviews with AI guardrails that monitor marketing, communications and partner content at scale. Its products cover marketing compliance review and approval, partner content monitoring and remediation, communications compliance across channels, and a real-time agent assistant, serving fintechs and neobanks, banks, crypto, trading and accounts receivable management firms. Sedric publishes a public API documented through a Postman-based developer portal at developers.sedric.ai.
image: https://cdn.prod.website-files.com/69a6bbfe628702168373eeab/69e78b9decfcc497d97bda7b_og-homepage.png
layout: provider
mcp_servers:
- description: Sedric's official hosted, read-only MCP server ("Sedric Insights") that connects Sedric marketing compliance data (MC Copilot pre-release drafts and MC Post 2.0 published assets) to Claude, ChatGPT, C
  name: Sedric Insights MCP
  slug: sedric-insights-mcp
modified: '2026-12-24'
name: Sedric AI
nav: Providers
network: true
overview: 'Sedric AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Communication Compliance API, Marketing Compliance API, and 1 more. Tagged areas include Company, Compliance, Artificial Intelligence, Financial Services, and RegTech.


  The Sedric AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Sedric AI''s developer surface includes changelog, authentication, documentation, support, engineering blog, pricing, YouTube channel, and 32 more developer resources.'
plans:
- name: Sedric AI Plans Pricing
  plan_count: 0
  slug: sedric-ai-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Sedric AI Rate Limits
  slug: sedric-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Sedric AI API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: sedric-ai-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.28
  coverage:
    artifact_dirs: 24
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 13.6
    developer_ergonomics: 43.6
    discoverability: 86.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sedric AI Authentication
  slug: sedric-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Sedric AI Domain Security
  slug: sedric-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Sedric AI Trust Center
  slug: sedric-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 2
skills:
- name: submit-marketing-asset
  slug: sedric-ai-submit-marketing-asset
  url: https://artifacts.apis.io/sedric-ai/skills/sedric-ai-submit-marketing-asset.md
- name: upload-and-evaluate-interactions
  slug: sedric-ai-upload-and-evaluate-interactions
  url: https://artifacts.apis.io/sedric-ai/skills/sedric-ai-upload-and-evaluate-interactions.md
slug: sedric-ai
tags:
- Company
- Compliance
- Artificial Intelligence
- Financial Services
- RegTech
- Marketing Compliance
- Communications Monitoring
website: https://sedric.ai
---
