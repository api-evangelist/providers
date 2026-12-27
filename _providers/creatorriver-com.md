---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 58.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Creator River Agentic Access
  operation_count: 26
  slug: creatorriver-com-agentic-access
  summary_line: 26 operations · 14 acting
api_count: 1
apis:
- baseURL: https://www.creatorriver.com/api/v1
  baseurl_source: declared
  description: The account API from Creator River — 1 operation(s) for account.
  name: Creator River Account API
  slug: creatorriver-com-account-api
- baseURL: https://www.creatorriver.com/api/v1
  baseurl_source: declared
  description: The campaigns API from Creator River — 5 operation(s) for campaigns.
  name: Creator River Campaigns API
  slug: creatorriver-com-campaigns-api
- baseURL: https://www.creatorriver.com/api/v1
  baseurl_source: declared
  description: The contacts API from Creator River — 1 operation(s) for contacts.
  name: Creator River Contacts API
  slug: creatorriver-com-contacts-api
- baseURL: https://www.creatorriver.com/api/v1
  baseurl_source: declared
  description: The conversations API from Creator River — 3 operation(s) for conversations.
  name: Creator River Conversations API
  slug: creatorriver-com-conversations-api
- baseURL: https://www.creatorriver.com/api/v1
  baseurl_source: declared
  description: The creators API from Creator River — 8 operation(s) for creators.
  name: Creator River Creators API
  slug: creatorriver-com-creators-api
- baseURL: https://www.creatorriver.com/api/v1
  baseurl_source: declared
  description: The emails API from Creator River — 1 operation(s) for emails.
  name: Creator River Emails API
  slug: creatorriver-com-emails-api
- baseURL: https://www.creatorriver.com/api/v1
  baseurl_source: declared
  description: The searches API from Creator River — 4 operation(s) for searches.
  name: Creator River Searches API
  slug: creatorriver-com-searches-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/creatorriver-com/capabilities/creatorriver-com-capability-edges.yml
  title: Creator River Business Capability Map
  type: CapabilityMap
  url: capabilities/creatorriver-com-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/creatorriver-com/integrations/creatorriver-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/creatorriver-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/creatorriver-com/agentic-access/creatorriver-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/creatorriver-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/creatorriver-com/rate-limits/creatorriver-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/creatorriver-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/creatorriver-com/plans/creatorriver-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/creatorriver-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/creatorriver-com/rules/creatorriver-com-rules.yml
  title: ''
  type: Spectral
  url: rules/creatorriver-com-rules.yml
- group: design
  href: https://artifacts.apis.io/creatorriver-com/json-ld/creatorriver-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/creatorriver-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/creatorriver-com/vocabulary/creatorriver-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/creatorriver-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/creatorriver-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/creatorriver-com/data-model/creatorriver-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/creatorriver-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/creatorriver-com/cli/creatorriver-com-cli.yml
  title: ''
  type: CLI
  url: cli/creatorriver-com-cli.yml
- group: design
  href: https://artifacts.apis.io/creatorriver-com/conventions/creatorriver-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/creatorriver-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/creatorriver-com/conventions/creatorriver-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/creatorriver-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/creatorriver-com/lifecycle/creatorriver-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/creatorriver-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/creatorriver-com/errors/creatorriver-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/creatorriver-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/creatorriver-com/errors/creatorriver-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/creatorriver-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/creatorriver-com/conformance/creatorriver-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/creatorriver-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/creatorriver-com/overlays/creatorriver-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/creatorriver-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/creatorriver-com/llms/creatorriver-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/creatorriver-com-llms.txt
- group: build
  href: https://artifacts.apis.io/creatorriver-com/mcp/creatorriver-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/creatorriver-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/creatorriver-com/mcp/creatorriver-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/creatorriver-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/creatorriver-com/well-known/creatorriver-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/creatorriver-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/creatorriver-com/hosts/creatorriver-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/creatorriver-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/creatorriver-com/vendors/creatorriver-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/creatorriver-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/creatorriver-com/packages/creatorriver-com-packages.yml
  title: ''
  type: SDKs
  url: packages/creatorriver-com-packages.yml
- group: build
  href: https://artifacts.apis.io/creatorriver-com/packages/creatorriver-com-packages.yml
  title: ''
  type: Packages
  url: packages/creatorriver-com-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.google.com/
- group: auth
  href: https://artifacts.apis.io/creatorriver-com/authentication/creatorriver-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/creatorriver-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.creatorriver.com/
- group: auth
  href: https://artifacts.apis.io/creatorriver-com/security/creatorriver-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/creatorriver-com-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.creatorriver.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.creatorriver.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.creatorriver.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.creatorriver.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.creatorriver.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/creatorriver
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.creatorriver.com/llms.txt
- group: build
  title: ''
  type: ChromeExtension
  url: https://chromewebstore.google.com/detail/creator-river-influencer/kblikbgponmlldkbiblgehlocajkfohj
- group: commercial
  href: https://artifacts.apis.io/creatorriver-com/terms/creatorriver-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/creatorriver-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/creatorriver-com/privacy/creatorriver-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/creatorriver-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/creatorriver-com/eligibility/creatorriver-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/creatorriver-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/creatorriver-com/ai-preferences/creatorriver-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/creatorriver-com-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/creatorriver/skills
created: '2026-11-04'
description: Creator River is an influencer search and outreach tool for brands and agencies, operated by Vibe Influencer Global INC, a Wyoming corporation (Sheridan, WY). It lets users search 1.8M+ YouTube, TikTok and Instagram creators in plain language, filter by creator and audience country, followers, average views, engagement and last post, reveal each creator's business email, and run outreach campaigns and track replies. Searching is free and credits are spent to open creators, reveal emails and send beyond the free daily emails. The same actions are exposed to AI agents through a remote MCP server (https://www.creatorriver.com/api/mcp), a REST API at https://www.creatorriver.com/api/v1 with an OpenAPI spec, a creatorriver CLI on npm, and a Chrome extension.
image: https://www.creatorriver.com/preview.png
jsonld:
- class_count: 1
  name: Creatorriver Com Context
  property_count: 1
  slug: creatorriver-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.creatorriver.com over streamable HTTP requiring OAuth; 26 tools listed.
  name: Creator River MCP Server
  slug: creator-river-mcp-server
modified: '2026-11-04'
name: Creator River
nav: Providers
network: true
overview: 'Creator River publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Campaigns API, Contacts API, and 4 more. Tagged areas include Company, Influencer Marketing, Creator Search, Influencer Outreach, and Email Finder.


  The Creator River catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Creator River''s developer surface includes CLI, documentation, authentication, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Creator River Plans Pricing
  plan_count: 6
  slug: creatorriver-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Creator River Rate Limits
  slug: creatorriver-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Creator River API Rules
  rule_count: 53
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 2
  slug: creatorriver-com-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.58
  coverage:
    artifact_dirs: 33
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 56.4
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Creator River Authentication
  slug: creatorriver-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Creator River Domain Security
  slug: creatorriver-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: find-creators
  slug: creatorriver-com-find-creators
  url: https://artifacts.apis.io/creatorriver-com/skills/creatorriver-com-find-creators.md
- name: run-outreach-campaign
  slug: creatorriver-com-run-outreach-campaign
  url: https://artifacts.apis.io/creatorriver-com/skills/creatorriver-com-run-outreach-campaign.md
- name: track-replies
  slug: creatorriver-com-track-replies
  url: https://artifacts.apis.io/creatorriver-com/skills/creatorriver-com-track-replies.md
slug: creatorriver-com
tags:
- Company
- Influencer Marketing
- Creator Search
- Influencer Outreach
- Email Finder
- YouTube
- TikTok
- Instagram
- MCP
- AI Agents
website: https://www.creatorriver.com/
---
