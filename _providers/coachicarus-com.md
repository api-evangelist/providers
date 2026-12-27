---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: documented
    event_surface_described: documented
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Coach Icarus Agentic Access
  operation_count: 1
  slug: coachicarus-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Hosted MCP server (Streamable HTTP, stateless) exposing 12 read-only tools over a runner's Garmin training, recovery and coaching data; personal API key via X-API-Key header or Bearer token, 100 reque
  name: Coach Icarus MCP Server
  slug: coach-icarus-mcp-server
- baseURL: https://www.coachicarus.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Agent API from Coach Icarus — 1 operation(s) for agent.
  name: Coach Icarus Agent API
  slug: coachicarus-com-agent-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/coachicarus-com/capabilities/coachicarus-com-capability-edges.yml
  title: Coach Icarus Business Capability Map
  type: CapabilityMap
  url: capabilities/coachicarus-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coachicarus-com/agentic-access/coachicarus-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coachicarus-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coachicarus-com/rate-limits/coachicarus-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coachicarus-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coachicarus-com/plans/coachicarus-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coachicarus-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coachicarus-com/rules/coachicarus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/coachicarus-com-rules.yml
- group: design
  href: https://artifacts.apis.io/coachicarus-com/json-ld/coachicarus-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coachicarus-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/coachicarus-com/vocabulary/coachicarus-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coachicarus-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coachicarus-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coachicarus-com/data-model/coachicarus-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coachicarus-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/coachicarus-com/conventions/coachicarus-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coachicarus-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coachicarus-com/authentication/coachicarus-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coachicarus-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/coachicarus-com/errors/coachicarus-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coachicarus-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coachicarus-com/conformance/coachicarus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coachicarus-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/coachicarus-com/overlays/coachicarus-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coachicarus-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coachicarus-com/llms/coachicarus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coachicarus-com-llms.txt
- group: build
  href: https://artifacts.apis.io/coachicarus-com/mcp/coachicarus-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coachicarus-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coachicarus-com/mcp/coachicarus-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coachicarus-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coachicarus-com/well-known/coachicarus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coachicarus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coachicarus-com/hosts/coachicarus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coachicarus-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/coachicarus-com/integrations/coachicarus-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coachicarus-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coachicarus-com/vendors/coachicarus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coachicarus-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.coachicarus.com/
- group: auth
  href: https://artifacts.apis.io/coachicarus-com/security/coachicarus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coachicarus-com-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.coachicarus.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.coachicarus.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.coachicarus.com/developers/quickstart
- group: auth
  title: ''
  type: Authentication
  url: https://www.coachicarus.com/developers/authentication
- group: design
  title: ''
  type: Webhooks
  url: https://www.coachicarus.com/developers/webhooks
- group: company
  title: ''
  type: Blog
  url: https://www.coachicarus.com/blog
- group: company
  title: ''
  type: About
  url: https://www.coachicarus.com/about
- group: operate
  title: ''
  type: FAQ
  url: https://www.coachicarus.com/faq
- group: operate
  title: ''
  type: Support
  url: https://www.coachicarus.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coachicarus.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coachicarus.com/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/coachicarus
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@runicarus
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/coach-icarus/id6789511547
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.coachicarus.app
- group: commercial
  href: https://artifacts.apis.io/coachicarus-com/terms/coachicarus-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coachicarus-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coachicarus-com/privacy/coachicarus-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coachicarus-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coachicarus-com/eligibility/coachicarus-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coachicarus-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coachicarus-com/ai-preferences/coachicarus-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coachicarus-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coachicarus-com/data-license/coachicarus-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coachicarus-com-data-license.yml
created: '2026-11-04'
description: Coach Icarus is an adaptive running coach that turns a runner's Garmin data — training, HRV, sleep and recovery — into a personal plan that adjusts every week, delivered through iOS and Android apps with a 14-day free preview. Its developer resources include a hosted MCP server (api.coachicarus.com/mcp) for AI assistants, personal API keys, a public agent discovery API, a published OpenAPI schema, bearer-token authentication and Garmin webhooks. The site also offers free running tools such as race pace, heart-rate zone and race time calculators.
image: https://www.coachicarus.com/og-image-v4.png
json_schemas:
- name: AgentProfile
  property_count: 4
  slug: coachicarus-com-agent-profile
jsonld:
- class_count: 1
  name: Coachicarus Com Context
  property_count: 4
  slug: coachicarus-com-context
layout: provider
mcp_servers:
- description: Hosted MCP server (Streamable HTTP) connecting AI assistants to a runner's Coach Icarus / Garmin training data. Every tool is read-only.
  name: Coach Icarus MCP Server
  slug: coach-icarus-mcp-server
modified: '2026-11-04'
name: Coach Icarus
nav: Providers
network: true
overview: 'Coach Icarus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Agent API, and 1 more. Tagged areas include Company, Running, Fitness, Coaching, and Garmin.


  The Coach Icarus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coach Icarus'' developer surface includes authentication, documentation, getting-started guide, engineering blog, FAQ, support, YouTube channel, and 36 more developer resources.'
plans:
- name: Coach Icarus Plans Pricing
  plan_count: 3
  slug: coachicarus-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Coach Icarus Rate Limits
  slug: coachicarus-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Coach Icarus API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: coachicarus-com-rules
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 47.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.92
  coverage:
    artifact_dirs: 33
    catalog_earned: 73.2
    catalog_earned_first_party: 20.0
    catalog_gap: 41.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 49.3
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.9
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
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Coach Icarus Authentication
  slug: coachicarus-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Coach Icarus Domain Security
  slug: coachicarus-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: discover-coach-icarus
  slug: coachicarus-com-discover-coach-icarus
  url: https://artifacts.apis.io/coachicarus-com/skills/coachicarus-com-discover-coach-icarus.md
slug: coachicarus-com
tags:
- Company
- Running
- Fitness
- Coaching
- Garmin
- Health
- Wearables
- MCP
- AI Agents
website: https://www.coachicarus.com/
---
