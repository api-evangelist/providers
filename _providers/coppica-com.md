---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Coppica Agentic Access
  operation_count: 60
  slug: coppica-com-agentic-access
  summary_line: 60 operations · 31 acting
api_count: 1
apis:
- description: Hosted Model Context Protocol server (remote HTTP, Bearer cpk_ API key per request; local stdio also documented) exposing 59 tools - 38 intent-shaped coppica_* tools plus 21 CRUD tools that mirror the
  name: Coppica MCP Server
  slug: coppica-mcp-server
- description: Free, keyless Model Context Protocol server (Streamable HTTP) that lets an AI plan and check marketing copy against the nine reader questions, search the persuasion techniques and run A/B test math, a
  name: Coppica Persuasion Taxonomy MCP Server
  slug: persuasion-taxonomy-mcp-server
- baseURL: https://coppica.com/api/v1
  baseurl_source: declared
  description: Client records the key can access.
  name: Coppica Clients API
  slug: coppica-com-clients-api
- baseURL: https://coppica.com/api/v1
  baseurl_source: declared
  description: The Deploy & track API from Coppica — 6 operation(s) for deploy & track.
  name: Coppica Deploy & track API
  slug: coppica-com-deploy-track-api
- baseURL: https://coppica.com/api/v1
  baseurl_source: declared
  description: Run bots and poll results.
  name: Coppica Generation API
  slug: coppica-com-generation-api
- baseURL: https://coppica.com/api/v1
  baseurl_source: declared
  description: Extract techniques and report outcomes.
  name: Coppica Learning loop API
  slug: coppica-com-learning-loop-api
- baseURL: https://coppica.com/api/v1
  baseurl_source: declared
  description: Bot catalog and the authenticated identity.
  name: Coppica Reference API
  slug: coppica-com-reference-api
- baseURL: https://coppica.com/api/v1
  baseurl_source: declared
  description: Campaigns, ideas, tasks, avatars, offers, stories.
  name: Coppica Resources API
  slug: coppica-com-resources-api
- baseURL: https://coppica.com/api/v1
  baseurl_source: declared
  description: Event subscriptions.
  name: Coppica Webhooks API
  slug: coppica-com-webhooks-api
artifact_total: 37
common:
- group: other
  href: https://artifacts.apis.io/coppica-com/capabilities/coppica-com-capability-edges.yml
  title: Coppica Business Capability Map
  type: CapabilityMap
  url: capabilities/coppica-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/coppica-com/agentic-access/coppica-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coppica-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coppica-com/rate-limits/coppica-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coppica-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coppica-com/plans/coppica-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coppica-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coppica-com/rules/coppica-com-rules.yml
  title: ''
  type: Spectral
  url: rules/coppica-com-rules.yml
- group: design
  href: https://artifacts.apis.io/coppica-com/json-ld/coppica-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coppica-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/coppica-com/vocabulary/coppica-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coppica-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coppica-com/data-model/coppica-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coppica-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/coppica-com/components/coppica-com-components.yml
  title: ''
  type: Components
  url: components/coppica-com-components.yml
- group: operate
  href: https://artifacts.apis.io/coppica-com/changelog/coppica-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coppica-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/coppica-com/conventions/coppica-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coppica-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/coppica-com/conventions/coppica-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coppica-com-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://coppica.com/docs/changelog
- group: design
  href: https://artifacts.apis.io/coppica-com/lifecycle/coppica-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coppica-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coppica-com/errors/coppica-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coppica-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coppica-com/conformance/coppica-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coppica-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/coppica-com/overlays/coppica-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coppica-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coppica-com/llms/coppica-com-taxonomy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coppica-com-taxonomy-llms.txt
- group: agent
  href: https://artifacts.apis.io/coppica-com/llms/coppica-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coppica-com-llms.txt
- group: build
  href: https://artifacts.apis.io/coppica-com/mcp/coppica-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coppica-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coppica-com/mcp/coppica-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coppica-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/coppica-com/hosts/coppica-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coppica-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/coppica-com/integrations/coppica-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coppica-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coppica-com/vendors/coppica-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coppica-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/coppica-com/packages/coppica-com-packages.yml
  title: ''
  type: SDKs
  url: packages/coppica-com-packages.yml
- group: build
  href: https://artifacts.apis.io/coppica-com/packages/coppica-com-packages.yml
  title: ''
  type: Packages
  url: packages/coppica-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/coppica-com/authentication/coppica-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coppica-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coppica-com/security/coppica-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coppica-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coppica.com/
- group: docs
  title: ''
  type: Documentation
  url: https://coppica.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://coppica.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://coppica.com/docs/guides
- group: agent
  title: ''
  type: AgentSkill
  url: https://coppica.com/docs/skills
- group: build
  title: ''
  type: Integrations
  url: https://coppica.com/docs/integrations
- group: other
  title: ''
  type: Glossary
  url: https://coppica.com/docs/glossary
- group: operate
  title: ''
  type: ChangeLog
  url: https://coppica.com/docs/changelog
- group: agent
  title: ''
  type: LLMsTxt
  url: https://coppica.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://coppica.com/pricing
- group: operate
  title: ''
  type: FAQ
  url: https://coppica.com/faq
- group: company
  title: ''
  type: About
  url: https://coppica.com/about
- group: other
  title: ''
  type: Taxonomy
  url: https://taxonomy.coppica.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coppica.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coppica.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@coppica.com
- group: company
  title: ''
  type: Twitter
  url: https://x.com/usecoppica
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Coppica
- group: commercial
  href: https://artifacts.apis.io/coppica-com/terms/coppica-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coppica-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coppica-com/privacy/coppica-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coppica-com-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/coppica-com/deprecation/coppica-com-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/coppica-com-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/coppica-com/eligibility/coppica-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coppica-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coppica-com/data-license/coppica-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coppica-com-data-license.yml
created: '2026-11-04'
description: Coppica (Coppica LLC, Oregon, US) is a persuasion learning platform for marketing copy. It writes ads, emails, landing pages, sales pages and VSL scripts from a client's past winners, maps every output to its published Persuasion Taxonomy (taxonomy.coppica.com, 9 roles and ~600 techniques), and reweights techniques per client from reported conversions (Meta and Google Ads sync, outcomes reporting). Developers get an alpha REST API at https://coppica.com/api/v1, a hosted MCP server for agents, agent skill files, and webhooks, with the output_id of each bot run serving as the join key for outcomes, drafts and attribution.
image: https://coppica.com/og-image.png
json_schemas:
- name: Bot
  property_count: 3
  slug: coppica-com-bot
- name: Client
  property_count: 5
  slug: coppica-com-client
- name: ExtractRequest
  property_count: 6
  slug: coppica-com-extract-request
- name: Generic
  property_count: 0
  slug: coppica-com-generic
- name: Identity
  property_count: 6
  slug: coppica-com-identity
- name: JobStatus
  property_count: 9
  slug: coppica-com-job-status
- name: OutcomeRequest
  property_count: 6
  slug: coppica-com-outcome-request
- name: OutcomeResult
  property_count: 7
  slug: coppica-com-outcome-result
- name: WebhookCreate
  property_count: 4
  slug: coppica-com-webhook-create
- name: Webhook
  property_count: 9
  slug: coppica-com-webhook
jsonld:
- class_count: 13
  name: Coppica Com Context
  property_count: 49
  slug: coppica-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.coppica.com requiring an API key; 10 tools listed.
  name: Coppica MCP Server
  slug: coppica-mcp-server
- description: Remote MCP server at taxonomy.coppica.com; 9 tools listed.
  name: Coppica Persuasion Taxonomy MCP Server
  slug: persuasion-taxonomy
modified: '2026-11-04'
name: Coppica
nav: Providers
network: true
overview: 'Coppica publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Clients API, Deploy & track API, Generation API, and 6 more. Tagged areas include Company, Marketing, Copywriting, Generative AI, and Advertising.


  The Coppica catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Coppica''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, FAQ, and 44 more developer resources.'
plans:
- name: Coppica Plans Pricing
  plan_count: 4
  slug: coppica-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 19
  name: Coppica Rate Limits
  slug: coppica-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Coppica API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 5
  slug: coppica-com-rules
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.01
  coverage:
    artifact_dirs: 35
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 72.8
    developer_ergonomics: 58.1
    discoverability: 75.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Coppica Authentication
  slug: coppica-com-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Coppica Domain Security
  slug: coppica-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 9
skills:
- name: coppica-backfill
  slug: coppica-com-backfill
  url: https://artifacts.apis.io/coppica-com/skills/coppica-com-backfill.md
- name: coppica-close-the-loop
  slug: coppica-com-close-the-loop
  url: https://artifacts.apis.io/coppica-com/skills/coppica-com-close-the-loop.md
- name: coppica-connect
  slug: coppica-com-connect
  url: https://artifacts.apis.io/coppica-com/skills/coppica-com-connect.md
- name: coppica-generate-ad-set
  slug: coppica-com-generate-ad-set
  url: https://artifacts.apis.io/coppica-com/skills/coppica-com-generate-ad-set.md
- name: coppica-generate-copy
  slug: coppica-com-generate-copy
  url: https://artifacts.apis.io/coppica-com/skills/coppica-com-generate-copy.md
- name: coppica-onboard-client
  slug: coppica-com-onboard-client
  url: https://artifacts.apis.io/coppica-com/skills/coppica-com-onboard-client.md
- name: coppica-optimization-loop
  slug: coppica-com-optimization-loop
  url: https://artifacts.apis.io/coppica-com/skills/coppica-com-optimization-loop.md
- name: coppica-overview
  slug: coppica-com-overview
  url: https://artifacts.apis.io/coppica-com/skills/coppica-com-overview.md
- name: coppica-signal-report
  slug: coppica-com-signal-report
  url: https://artifacts.apis.io/coppica-com/skills/coppica-com-signal-report.md
slug: coppica-com
tags:
- Company
- Marketing
- Copywriting
- Generative AI
- Advertising
- Conversion Tracking
- Attribution
- MCP
- AI Agents
website: https://coppica.com/
---
