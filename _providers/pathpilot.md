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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_registry_listing: na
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Developer API for PathPilot Collections: list voice agents, import customer files into campaigns (with dry-run validation), poll async jobs, trigger campaign runs, add contacts to a campaign''s do-not-'
  name: PathPilot Collections API
  slug: pathpilot-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/pathpilot/rules/pathpilot-rules.yml
  title: ''
  type: Spectral
  url: rules/pathpilot-rules.yml
- group: design
  href: https://artifacts.apis.io/pathpilot/vocabulary/pathpilot-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pathpilot-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pathpilot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pathpilot/conventions/pathpilot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pathpilot-conventions.yml
- group: start
  href: https://artifacts.apis.io/pathpilot/sandbox/pathpilot-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pathpilot-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getpathpilot.com/
- group: auth
  href: https://artifacts.apis.io/pathpilot/security/pathpilot-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pathpilot-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pathpilot/authentication/pathpilot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pathpilot-authentication.yml
- group: design
  href: https://artifacts.apis.io/pathpilot/conformance/pathpilot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pathpilot-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pathpilot/llms/pathpilot-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pathpilot-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/pathpilot/llms/pathpilot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pathpilot-llms.txt
- group: other
  href: https://artifacts.apis.io/pathpilot/a2a/pathpilot-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pathpilot-a2a.yml
- group: build
  href: https://artifacts.apis.io/pathpilot/mcp/pathpilot-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/pathpilot-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/pathpilot/mcp/pathpilot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pathpilot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pathpilot/well-known/pathpilot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pathpilot-well-known.yml
- group: other
  href: https://artifacts.apis.io/pathpilot/hosts/pathpilot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pathpilot-hosts.yml
- group: build
  href: https://artifacts.apis.io/pathpilot/integrations/pathpilot-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pathpilot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pathpilot/vendors/pathpilot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pathpilot-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getpathpilot.com/
- group: auth
  href: https://artifacts.apis.io/pathpilot/security/pathpilot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathpilot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getpathpilot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getpathpilot.com/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getpathpilot.com/products/collections-api
- group: company
  title: ''
  type: Blog
  url: https://www.getpathpilot.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getpathpilot.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getpathpilot.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.getpathpilot.com/demo/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getpathpilot/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/pathpilotagents
- group: other
  title: ''
  type: DataResidency
  url: https://www.getpathpilot.com/privacy
created: '2026-12-23'
description: PathPilot builds AI agents for credit and collections operations at banks, fintechs and lenders in the United States and Latin America. Its products cover voice-first outbound Collections (Twilio dispatch, Asterisk call routing, ElevenLabs voice agents), a WhatsApp Loan Origination agent that collects and validates applications and calls the lender's decisioning engines, and Quality, which scores every customer interaction against configurable rubrics. A Collections developer API under /api/v1/developer/* lets lenders list agents, import campaigns, run them, suppress contacts and read call results with an organization API key; full references and keys are issued on request. Backed by Y Combinator.
image: https://framerusercontent.com/assets/Qt4nmRgsfrr0Lghl1iqKVxRT79Y.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.getpathpilot.com; 3 tools listed.
  name: PathPilot documentation MCP server
  slug: pathpilot
modified: '2026-12-23'
name: PathPilot
nav: Providers
network: true
overview: 'PathPilot is listed with 1 API on the [APIs.io](https://apis.io/) network: Collections API. Tagged areas include Company, Artificial Intelligence, AI Agents, Collection, and Lending.


  The PathPilot catalog on APIs.io includes 1 Spectral governance ruleset.


  PathPilot''s developer surface includes sandbox, authentication, documentation, API reference, engineering blog, signup flow, and 24 more developer resources.'
plans:
- name: PathPilot Plans Pricing
  plan_count: 0
  slug: pathpilot-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: PathPilot Rate Limits
  slug: pathpilot-rate-limits
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: PathPilot API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: pathpilot-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.25
      facet: regulatory
      mean: 17.9
      score: 26.2
      weight: 0.15
    base: 28.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.44
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 39.0
    discoverability: 66.7
    operational_transparency: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PathPilot Authentication
  slug: pathpilot-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PathPilot Domain Security
  slug: pathpilot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PathPilot Trust Center
  slug: pathpilot-trust-center
  summary_line: SOC 2 Type II
skill_count: 1
skills:
- name: pathpilot-run-collections-campaign
  slug: pathpilot-run-collections-campaign
  url: https://artifacts.apis.io/pathpilot/skills/pathpilot-run-collections-campaign.md
slug: pathpilot
tags:
- Company
- Artificial Intelligence
- AI Agents
- Collection
- Lending
- Fintech
- Voice AI
- WhatsApp
- Quality Assurance
website: https://www.getpathpilot.com/
---
