---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 44.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.newtqnia.com
  baseurl_source: declared
  conformant_ops: 2
  description: The News API from NewTqnia | Technology News, AI and Innovation — 2 operation(s) for news.
  name: NewTqnia | Technology News, AI and Innovation News API
  phrasing_intents:
  - id: getTodaysNews
    intent: Get today's news by Asia/Dubai day
    question: What tech news was published today in my locale?
  - id: getLatestNews
    intent: Get the latest published headlines
    question: What is the most recently published headline?
  phrasing_ops: 2
  slug: newtqnia-news-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/newtqnia/capabilities/newtqnia-capability-edges.yml
  title: NewTqnia | Technology News, AI and Innovation Business Capability Map
  type: CapabilityMap
  url: capabilities/newtqnia-capability-edges.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://newtqnia.com/en/feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.newtqnia.com/
- group: agent
  title: ''
  type: MCPServer
  url: https://newtqnia.com/mcp
- group: other
  href: https://artifacts.apis.io/newtqnia/overlays/newtqnia-daily-digest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/newtqnia-daily-digest-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://newtqnia.com/en/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://newtqnia.com/en/connect
- group: operate
  title: ''
  type: Support
  url: https://newtqnia.com/en/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/newtqnia
- group: start
  title: ''
  type: SignUp
  url: https://newtqnia.com/en/register
- group: start
  title: ''
  type: Login
  url: https://newtqnia.com/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://newtqnia.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://newtqnia.com/en/privacy
- group: build
  href: https://artifacts.apis.io/newtqnia/packages/newtqnia-packages.yml
  title: ''
  type: Packages
  url: packages/newtqnia-packages.yml
- group: build
  href: https://artifacts.apis.io/newtqnia/packages/newtqnia-packages.yml
  title: ''
  type: SDKs
  url: packages/newtqnia-packages.yml
- group: design
  href: https://artifacts.apis.io/newtqnia/components/newtqnia-components.yml
  title: ''
  type: Components
  url: components/newtqnia-components.yml
- group: agent
  href: https://artifacts.apis.io/newtqnia/well-known/newtqnia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/newtqnia-well-known.yml
- group: auth
  href: https://artifacts.apis.io/newtqnia/authentication/newtqnia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/newtqnia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/newtqnia/scopes/newtqnia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/newtqnia-scopes.yml
- group: design
  href: https://artifacts.apis.io/newtqnia/conventions/newtqnia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/newtqnia-conventions.yml
- group: design
  href: https://artifacts.apis.io/newtqnia/errors/newtqnia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/newtqnia-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/newtqnia/rate-limits/newtqnia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/newtqnia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/newtqnia/plans/newtqnia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/newtqnia-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/newtqnia/lifecycle/newtqnia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/newtqnia-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/newtqnia/changelog/newtqnia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/newtqnia-changelog.yml
- group: design
  href: https://artifacts.apis.io/newtqnia/conformance/newtqnia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/newtqnia-conformance.yml
- group: auth
  href: https://artifacts.apis.io/newtqnia/security/newtqnia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newtqnia-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/newtqnia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/newtqnia/terms/newtqnia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/newtqnia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/newtqnia/privacy/newtqnia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/newtqnia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/newtqnia/eligibility/newtqnia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/newtqnia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/newtqnia/ai-preferences/newtqnia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/newtqnia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/newtqnia/data-license/newtqnia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/newtqnia-data-license.yml
created: '2026-08-28'
description: 'An independent bilingual (English/Arabic) technology newsroom covering artificial intelligence, cybersecurity, developer tools, science, space, robotics, energy and global technology policy. NewTqnia ships a genuinely keyless public REST news API (the Daily Digest, at api.newtqnia.com), an OpenAPI 3.1 contract, a hosted Streamable-HTTP MCP server whose tools/list is anonymously discoverable, an llms.txt, OAuth 2.1 + PKCE discovery documents, an embeddable news widget with a WordPress plugin, and four MIT-licensed first-party SDKs for Python, Node/TypeScript, PHP and Go. Every API response carries its own attribution licence: displaying ''Powered by NewTqnia'' with a visible link and preserving the returned article URLs is a condition of use.'
examples:
- key_count: 1
  name: NewTqnia | Technology News, AI and Innovation Error 404
  slug: newtqnia-error-404
- key_count: 11
  name: NewTqnia | Technology News, AI and Innovation Getlatestnews 200 Ar
  slug: newtqnia-getLatestNews-200-ar
- key_count: 12
  name: NewTqnia | Technology News, AI and Innovation Gettodaysnews 200
  slug: newtqnia-getTodaysNews-200
finops:
- has_sources: true
  method: derived
  name: NewTqnia | Technology News, AI and Innovation Finops
  primary_unit: ''
  service_category: ''
  slug: newtqnia-finops
  template: true
image: https://newtqnia.com/storage/social/ce46e49c898edb9ac69deab4c3a4cf41bf569102-1200x630.jpg
layout: provider
mcp_servers:
- description: ''
  name: NewTqnia | Technology News, AI and Innovation MCP Server
  slug: mcp
modified: '2026-10-06'
name: NewTqnia | Technology News, AI and Innovation
nav: Providers
network: true
overview: 'NewTqnia | Technology News, AI and Innovation publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: News API. Tagged areas include News API, News, Technology, Artificial Intelligence, and Cybersecurity.


  The NewTqnia | Technology News, AI and Innovation catalog on APIs.io includes 1 Spectral governance ruleset.


  NewTqnia | Technology News, AI and Innovation''s developer surface includes getting-started guide, support, signup flow, authentication, changelog, and 28 more developer resources.'
plans:
- name: NewTqnia | Technology News, AI and Innovation Plans Pricing
  plan_count: 3
  slug: newtqnia-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: NewTqnia | Technology News, AI and Innovation Rate Limits
  slug: newtqnia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: NewTqnia | Technology News, AI and Innovation API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: newtqnia-rules
scopes:
- name: NewTqnia | Technology News, AI and Innovation Scopes
  scope_count: 2
  slug: newtqnia-scopes
  summary_line: 2 scopes · authorization_code
score:
  band: strong
  composite: 58.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 56.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.75
  coverage:
    artifact_dirs: 39
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 58.5
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 58.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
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
screenshot: https://apis.io/screenshots/newtqnia/newtqnia-2026-09-02T150744.png
security:
- kind: authentication
  name: NewTqnia | Technology News, AI and Innovation Authentication
  slug: newtqnia-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: NewTqnia | Technology News, AI and Innovation Domain Security
  slug: newtqnia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: newtqnia-daily-digest
  slug: newtqnia-daily-digest
  url: https://artifacts.apis.io/newtqnia/skills/newtqnia-daily-digest.md
- name: newtqnia-mcp-research
  slug: newtqnia-mcp-research
  url: https://artifacts.apis.io/newtqnia/skills/newtqnia-mcp-research.md
slug: newtqnia
tags:
- News API
- News
- Technology
- Artificial Intelligence
- Cybersecurity
- Developer Tools
- Cloud Computing
- Media
- Publishing
website: https://www.newtqnia.com/
---
