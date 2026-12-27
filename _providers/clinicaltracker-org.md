---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API for ClinicalTracker.org''s clinical trial monitoring tools (search ClinicalTrials.gov, EU CTIS and openFDA, study change history, comparisons, watchlists). The homepage states "Developers can '
  name: ClinicalTracker.org Clinical API
  slug: clinical-api
- description: Remote MCP connector (Streamable HTTP) advertised on the homepage. https://clinicaltracker.org/mcp requires sign-in (401 anonymously); the search-only https://clinicaltracker.org/mcp/public answers in
  name: ClinicalTracker.org MCP Connector
  slug: mcp-server
artifact_total: 9
common:
- group: build
  href: https://artifacts.apis.io/clinicaltracker-org/integrations/clinicaltracker-org-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/clinicaltracker-org-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/clinicaltracker-org/plans/clinicaltracker-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clinicaltracker-org-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://clinicaltracker.org/security
- group: auth
  href: https://artifacts.apis.io/clinicaltracker-org/security/clinicaltracker-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/clinicaltracker-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clinicaltracker-org/authentication/clinicaltracker-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clinicaltracker-org-authentication.yml
- group: agent
  href: https://artifacts.apis.io/clinicaltracker-org/mcp/clinicaltracker-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clinicaltracker-org-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clinicaltracker-org/well-known/clinicaltracker-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clinicaltracker-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/clinicaltracker-org/hosts/clinicaltracker-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clinicaltracker-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/clinicaltracker-org/vendors/clinicaltracker-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clinicaltracker-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clinicaltracker-org/security/clinicaltracker-org-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clinicaltracker-org-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clinicaltracker-org/security/clinicaltracker-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clinicaltracker-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clinicaltracker-org/security/clinicaltracker-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clinicaltracker-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clinicaltracker.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://clinicaltracker.org/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://clinicaltracker.org/#signup
- group: operate
  title: ''
  type: Support
  url: https://agentstructure.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentstructure.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentstructure.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://agentstructure.ai/blog
created: '2026-11-04'
description: ClinicalTracker.org is a clinical trial monitoring service operated by AgentStructure.AI, an American LLC founded in 2026. It watches ClinicalTrials.gov and openFDA and emails users, or tells their AI assistant, when a followed trial or FDA record changes (new recruiting sites, status changes, posted results, approvals, recalls, label changes), always linking to the official record. It is offered as a remote MCP connector (https://clinicaltracker.org/mcp, plus a sign-in-free search-only connector at /mcp/public) for Claude, ChatGPT and other MCP apps, and the site states developers can call the same tools over REST at https://clinicaltracker.org/api/clinical/v1. A Free tier is available; Premium is announced as coming soon.
image: https://clinicaltracker.org/logos/clinicaltracker-180.png
layout: provider
mcp_servers:
- description: 'ClinicalTracker.org (operated by AgentStructure.AI) advertises two remote Streamable HTTP MCP connectors on its homepage: https://clinicaltracker.org/mcp (requires sign-in; 401 anonymously) and the si'
  name: ClinicalTracker.org MCP Server
  slug: clinicaltracker-org-mcp-yml
modified: '2026-11-04'
name: ClinicalTracker.org
nav: Providers
network: true
overview: 'ClinicalTracker.org is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clinical Trials, Healthcare, Life Sciences, and FDA.


  ClinicalTracker.org''s developer surface includes authentication, pricing, signup flow, support, engineering blog, and 14 more developer resources.'
plans:
- name: ClinicalTracker.org Plans Pricing
  plan_count: 2
  slug: clinicaltracker-org-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: ClinicalTracker.org Rate Limits
  slug: clinicaltracker-org-rate-limits
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 12.1
      score: 24.9
      weight: 0.15
    base: 23.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.99
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 56.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClinicalTracker.org Authentication
  slug: clinicaltracker-org-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ClinicalTracker.org Domain Security
  slug: clinicaltracker-org-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ClinicalTracker.org Vulnerability Disclosure
  slug: clinicaltracker-org-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ClinicalTracker.org Trust Center
  slug: clinicaltracker-org-trust-center
  summary_line: trust center published
slug: clinicaltracker-org
tags:
- Company
- Clinical Trials
- Healthcare
- Life Sciences
- FDA
- Monitoring
- Alerts
- MCP
- AI Assistant
- Open Data
website: https://clinicaltracker.org/
---
