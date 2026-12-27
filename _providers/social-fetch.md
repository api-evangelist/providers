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
  - scopes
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
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 3
  name: Social Fetch Agentic Access
  operation_count: 1232
  slug: social-fetch-agentic-access
  summary_line: 1232 operations · 30 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.socialfetch.dev
  baseurl_source: declared
  description: REST API that fetches public data from social platforms and the web on request and returns it in one { data, meta } envelope. It also runs Boolean queries across platforms, bulk jobs, and scheduled mo
  name: Social Fetch API
  slug: social-fetch-api
artifact_total: 18
asyncapis:
- description: ''
  name: Social Fetch Webhooks
  slug: social-fetch-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/social-fetch/agentic-access/social-fetch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/social-fetch-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/social-fetch/rate-limits/social-fetch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/social-fetch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/social-fetch/plans/social-fetch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/social-fetch-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/social-fetch/rules/social-fetch-rules.yml
  title: ''
  type: Spectral
  url: rules/social-fetch-rules.yml
- group: design
  href: https://artifacts.apis.io/social-fetch/json-ld/social-fetch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/social-fetch-context.jsonld
- group: design
  href: https://artifacts.apis.io/social-fetch/vocabulary/social-fetch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/social-fetch-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/social-fetch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/social-fetch/asyncapi/social-fetch-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/social-fetch-webhooks.yml
- group: design
  href: https://artifacts.apis.io/social-fetch/data-model/social-fetch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/social-fetch-data-model.yml
- group: build
  href: https://artifacts.apis.io/social-fetch/cli/social-fetch-cli.yml
  title: ''
  type: CLI
  url: cli/social-fetch-cli.yml
- group: operate
  href: https://artifacts.apis.io/social-fetch/changelog/social-fetch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/social-fetch-changelog.yml
- group: design
  href: https://artifacts.apis.io/social-fetch/conventions/social-fetch-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/social-fetch-conventions.yml
- group: design
  href: https://artifacts.apis.io/social-fetch/conventions/social-fetch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/social-fetch-conventions.yml
- group: auth
  href: https://artifacts.apis.io/social-fetch/scopes/social-fetch-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/social-fetch-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.socialfetch.dev/docs/changelog
- group: design
  href: https://artifacts.apis.io/social-fetch/lifecycle/social-fetch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/social-fetch-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/social-fetch/errors/social-fetch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/social-fetch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/social-fetch/conformance/social-fetch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/social-fetch-conformance.yml
- group: other
  href: https://artifacts.apis.io/social-fetch/overlays/social-fetch-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/social-fetch-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/social-fetch/llms/social-fetch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/social-fetch-llms.txt
- group: build
  href: https://artifacts.apis.io/social-fetch/mcp/social-fetch-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/social-fetch-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/social-fetch/mcp/social-fetch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/social-fetch-mcp.yml
- group: auth
  href: https://artifacts.apis.io/social-fetch/well-known/social-fetch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/social-fetch-security.txt
- group: agent
  href: https://artifacts.apis.io/social-fetch/well-known/social-fetch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/social-fetch-well-known.yml
- group: other
  href: https://artifacts.apis.io/social-fetch/hosts/social-fetch-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/social-fetch-hosts.yml
- group: build
  href: https://artifacts.apis.io/social-fetch/integrations/social-fetch-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/social-fetch-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/social-fetch/vendors/social-fetch-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/social-fetch-vendors.yml
- group: build
  href: https://artifacts.apis.io/social-fetch/packages/social-fetch-packages.yml
  title: ''
  type: Packages
  url: packages/social-fetch-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.socialfetch.dev/security
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@socialfetch/sdk
- group: other
  title: ''
  type: Leadership
  url: https://www.socialfetch.dev/team
- group: auth
  href: https://artifacts.apis.io/social-fetch/authentication/social-fetch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/social-fetch-authentication.yml
- group: auth
  href: https://artifacts.apis.io/social-fetch/security/social-fetch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/social-fetch-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/social-fetch/security/social-fetch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/social-fetch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/social-fetch/security/social-fetch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/social-fetch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.socialfetch.dev
- group: docs
  title: ''
  type: Documentation
  url: https://www.socialfetch.dev/docs
- group: start
  title: ''
  type: Portal
  url: https://www.socialfetch.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.socialfetch.dev/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.socialfetch.dev/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.socialfetch.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.socialfetch.dev/blog
- group: operate
  title: ''
  type: Support
  url: https://www.socialfetch.dev/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.socialfetch.dev/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.socialfetch.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.socialfetch.dev/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/social-freak-ltd
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.socialfetch.dev/docs/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.socialfetch.dev
- group: build
  title: ''
  type: Postman
  url: https://www.socialfetch.dev/integrations/postman/social-fetch.postman_collection.json
- group: build
  title: ''
  type: Integrations
  url: https://www.socialfetch.dev/docs/integrations
- group: other
  title: ''
  type: Subprocessors
  url: https://www.socialfetch.dev/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.socialfetch.dev/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.socialfetch.dev/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.socialfetch.dev/dpa
created: '2026-12-25'
description: Social Fetch is a hosted scraping API for public social media and web data, operated by Social Freak Ltd in the UK. One REST API returns profiles, posts, comments, followers, transcripts and search results from platforms such as TikTok, Instagram, YouTube, X, Reddit, LinkedIn and Facebook in a single JSON envelope. The data is retrieved live from third-party platforms that Social Fetch is not affiliated with, covers only what is publicly visible, and can contain personal data, so callers need their own lawful basis for using it. Access is by API key and prepaid credits, by pay-per-call x402 payments, or through a hosted MCP server.
image: https://www.socialfetch.dev/og/home?v=d3-1141-88-8M-99.8
json_schemas:
- name: LinkedInV2Activity
  property_count: 13
  slug: social-fetch-linked-in-v2-activity
jsonld:
- class_count: 1
  name: Social Fetch Context
  property_count: 13
  slug: social-fetch-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.socialfetch.dev over streamable HTTP requiring OAuth; 47 tools listed.
  name: Social Fetch
  slug: social-fetch
modified: '2026-12-25'
name: Social Fetch
nav: Providers
network: true
overview: 'Social Fetch is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Web Scraping, Data, Social Listening, and Creators.


  The Social Fetch catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Social Fetch''s developer surface includes CLI, changelog, authentication, documentation, developer portal, API reference, getting-started guide, and 48 more developer resources.'
plans:
- name: Social Fetch Plans Pricing
  plan_count: 8
  slug: social-fetch-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 13
  name: Social Fetch Rate Limits
  slug: social-fetch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Social Fetch API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 7
  slug: social-fetch-rules
scopes:
- name: Social Fetch Scopes
  scope_count: 5
  slug: social-fetch-scopes
  summary_line: 5 scopes
score:
  band: exemplar
  composite: 81.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.84
      facet: regulatory
      mean: 15.1
      score: 60.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 71.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 81.18
  coverage:
    artifact_dirs: 30
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 64.2
    developer_ergonomics: 83.7
    discoverability: 93.3
    operational_transparency: 85.7
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 60.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Social Fetch Authentication
  slug: social-fetch-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Social Fetch Domain Security
  slug: social-fetch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Social Fetch Vulnerability Disclosure
  slug: social-fetch-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Social Fetch Trust Center
  slug: social-fetch-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: linkedin-company-research
  slug: linkedin-company-research
  url: https://artifacts.apis.io/social-fetch/skills/linkedin-company-research.md
- name: npm-package-due-diligence
  slug: npm-package-due-diligence
  url: https://artifacts.apis.io/social-fetch/skills/npm-package-due-diligence.md
- name: socialfetch
  slug: social-fetch-provider-skill
  url: https://artifacts.apis.io/social-fetch/skills/social-fetch-provider-skill.md
- name: yelp-review-research
  slug: yelp-review-research
  url: https://artifacts.apis.io/social-fetch/skills/yelp-review-research.md
slug: social-fetch
tags:
- Social Media
- Web Scraping
- Data
- Social Listening
- Creators
- Transcripts
- Search
- Monitoring
- MCP
- x402
website: https://www.socialfetch.dev
---
