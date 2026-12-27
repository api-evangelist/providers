---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://www.characterquilt.com
  baseurl_source: spec
  description: The Branding API from CharacterQuilt — 2 operation(s) for branding.
  name: CharacterQuilt Branding API
  slug: characterquilt-branding-api
- baseURL: https://www.characterquilt.com
  baseurl_source: spec
  description: The Discovery API from CharacterQuilt — 1 operation(s) for discovery.
  name: CharacterQuilt Discovery API
  slug: characterquilt-discovery-api
- description: 'CharacterQuilt''s hosted Model Context Protocol server, the agent-facing surface of its marketing agent runtime. Live and OAuth-protected at https://mcp.characterquilt.com/api/mcp: an anonymous request'
  name: CharacterQuilt MCP Server
  slug: characterquilt-mcp-server
artifact_total: 14
collections:
- collection_type: open
  name: CharacterQuilt Brand Profiles Branding API
  slug: open-characterquilt-branding-api
- collection_type: open
  name: CharacterQuilt Brand Profiles Branding Discovery API
  slug: open-characterquilt-discovery-api
common:
- group: other
  href: https://artifacts.apis.io/characterquilt/capabilities/characterquilt-capability-edges.yml
  title: CharacterQuilt Business Capability Map
  type: CapabilityMap
  url: capabilities/characterquilt-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/characterquilt/mcp/characterquilt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/characterquilt-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.characterquilt.com
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.characterquilt.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.characterquilt.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.characterquilt.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cal.com/clintvburgess/website-demo-request
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.characterquilt.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.characterquilt.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:hello@characterquilt.com
- group: auth
  href: https://artifacts.apis.io/characterquilt/security/characterquilt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/characterquilt-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/characterquilt/well-known/characterquilt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/characterquilt-well-known.yml
- group: auth
  href: https://artifacts.apis.io/characterquilt/authentication/characterquilt-authentication.yml
  title: ''
  type: Authentication
  url: authentication/characterquilt-authentication.yml
- group: auth
  href: https://artifacts.apis.io/characterquilt/scopes/characterquilt-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/characterquilt-scopes.yml
- group: build
  href: https://artifacts.apis.io/characterquilt/mcp/characterquilt-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/characterquilt-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/characterquilt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/characterquilt/conventions/characterquilt-conventions.yml
  title: ''
  type: Conventions
  url: conventions/characterquilt-conventions.yml
- group: design
  href: https://artifacts.apis.io/characterquilt/conformance/characterquilt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/characterquilt-conformance.yml
- group: design
  href: https://artifacts.apis.io/characterquilt/lifecycle/characterquilt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/characterquilt-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/characterquilt/rate-limits/characterquilt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/characterquilt-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/characterquilt/plans/characterquilt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/characterquilt-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/characterquilt/packages/characterquilt-packages.yml
  title: ''
  type: Packages
  url: packages/characterquilt-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/characterquilt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/characterquilt/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/characterquilt
- group: commercial
  href: https://artifacts.apis.io/characterquilt/terms/characterquilt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/characterquilt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/characterquilt/privacy/characterquilt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/characterquilt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/characterquilt/eligibility/characterquilt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/characterquilt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/characterquilt/ai-preferences/characterquilt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/characterquilt-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/characterquilt/data-license/characterquilt-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/characterquilt-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/characterquilt/dinner-play-skill
created: '2026-07-17'
description: 'CharacterQuilt is an AI-native marketing infrastructure company (Y Combinator Spring 2026) building computer-use agents that design and deploy enterprise marketing campaigns end-to-end. Marketing teams submit a brief and CharacterQuilt''s agents handle audience segmentation, on-brand creative generation, brand validation, and direct deployment into existing tools such as HubSpot, Marketo, WordPress, and LinkedIn — collapsing work that once took multiple agencies, ten tools, and six weeks into roughly an hour. Alongside the product, CharacterQuilt publishes a public, machine-readable brand-profiles data surface at /branding/<slug>.json: colors, typography, logos, components, and personality extracted from thousands of companies'' live websites, intended for agents, designers, and AI tools. Founded by Bhairav Mehta (CEO) and Clint Burgess and based in San Francisco.'
finops:
- has_sources: true
  method: derived
  name: CharacterQuilt Finops
  primary_unit: ''
  service_category: ''
  slug: characterquilt-finops
  template: true
image: https://cdn.prod.website-files.com/678e847c65f5a9cc363424b0/68d6b1531e1346581672508b_Open%20Graph%20Image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP.
  name: CharacterQuilt MCP Server
  slug: characterquilt
modified: '2026-08-13'
name: CharacterQuilt
nav: Providers
network: true
overview: 'CharacterQuilt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Branding API, Discovery API, and 1 more. Tagged areas include Company, Marketing, Artificial Intelligence, AI Agents, and Marketing Automation.


  The CharacterQuilt catalog on APIs.io includes 1 Spectral governance ruleset.


  CharacterQuilt''s developer surface includes engineering blog, pricing, signup flow, support, authentication, and 26 more developer resources.'
plans:
- name: CharacterQuilt Plans Pricing
  plan_count: 3
  slug: characterquilt-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: CharacterQuilt Rate Limits
  slug: characterquilt-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: CharacterQuilt API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: characterquilt-rules
scopes:
- name: CharacterQuilt Scopes
  scope_count: 5
  slug: characterquilt-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 42.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.73
  coverage:
    artifact_dirs: 37
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 53.3
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 44.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/characterquilt/characterquilt-2026-07-25T205053.png
security:
- kind: authentication
  name: CharacterQuilt Authentication
  slug: characterquilt-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CharacterQuilt Domain Security
  slug: characterquilt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: running-dinner-campaigns
  slug: running-dinner-campaigns
slug: characterquilt
tags:
- Company
- Marketing
- Artificial Intelligence
- AI Agents
- Marketing Automation
- Campaign Management
- Brand Identity
- Computer Use Agents
- Y Combinator
- Data
- MCP
website: https://www.characterquilt.com
---
