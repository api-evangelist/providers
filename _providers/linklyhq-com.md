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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Linkly Agentic Access
  operation_count: 26
  slug: linklyhq-com-agentic-access
  summary_line: 26 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.linklyhq.com
  baseurl_source: declared
  description: 'Click analytics: time series and breakdowns by country, referrer, device and more.'
  name: Linkly Clicks API
  slug: linklyhq-com-clicks-api
- baseURL: https://api.linklyhq.com
  baseurl_source: declared
  description: Report purchases, signups and other conversions so they are attributed back to the link that drove them.
  name: Linkly Conversions API
  slug: linklyhq-com-conversions-api
- baseURL: https://api.linklyhq.com
  baseurl_source: declared
  description: Manage the custom (branded) domains that short links can use.
  name: Linkly Domains API
  slug: linklyhq-com-domains-api
- baseURL: https://api.linklyhq.com
  baseurl_source: declared
  description: Create, update, list, export, delete and restore short links.
  name: Linkly Links API
  slug: linklyhq-com-links-api
- baseURL: https://api.linklyhq.com
  baseurl_source: declared
  description: 'Real-time push: subscribe an HTTPS endpoint to receive a POST for every click (and link.created / link.updated / link.deleted events).'
  name: Linkly Webhooks API
  slug: linklyhq-com-webhooks-api
- baseURL: https://api.linklyhq.com
  baseurl_source: declared
  description: Discover the workspaces (accounts) an API key can act on. Every other call is scoped to a workspace_id.
  name: Linkly Workspaces API
  slug: linklyhq-com-workspaces-api
artifact_total: 20
asyncapis:
- description: ''
  name: Linklyhq Com Webhooks
  slug: linklyhq-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/linklyhq-com/capabilities/linklyhq-com-capability-edges.yml
  title: Linkly Business Capability Map
  type: CapabilityMap
  url: capabilities/linklyhq-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/linklyhq-com/agentic-access/linklyhq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/linklyhq-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/linklyhq-com/plans/linklyhq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/linklyhq-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/linklyhq-com/rules/linklyhq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/linklyhq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/linklyhq-com/json-ld/linklyhq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/linklyhq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/linklyhq-com/vocabulary/linklyhq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/linklyhq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/linklyhq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/linklyhq-com/asyncapi/linklyhq-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/linklyhq-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/linklyhq-com/data-model/linklyhq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/linklyhq-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/linklyhq-com/cli/linklyhq-com-cli.yml
  title: ''
  type: CLI
  url: cli/linklyhq-com-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://linklyhq.com/security
- group: design
  href: https://artifacts.apis.io/linklyhq-com/errors/linklyhq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/linklyhq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/linklyhq-com/conformance/linklyhq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/linklyhq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/linklyhq-com/llms/linklyhq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linklyhq-com-llms.txt
- group: other
  href: https://artifacts.apis.io/linklyhq-com/hosts/linklyhq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linklyhq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/linklyhq-com/vendors/linklyhq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linklyhq-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://linklyhq.com/support/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linklyhq.com/support/terms
- group: operate
  title: ''
  type: Support
  url: https://linklyhq.com/support
- group: auth
  title: ''
  type: Security
  url: https://linklyhq.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linklyhq.com/support/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://linklyhq.com/pricing
- group: start
  title: ''
  type: Login
  url: https://go.linklyhq.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Linkly-HQ
- group: operate
  title: ''
  type: ChangeLog
  url: https://linklyhq.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://linklyhq.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.linklyhq.com</span
- group: docs
  title: ''
  type: APIReference
  url: https://linklyhq.com/url-shortener-api-reference
- group: auth
  href: https://artifacts.apis.io/linklyhq-com/authentication/linklyhq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/linklyhq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/linklyhq-com/security/linklyhq-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linklyhq-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/linklyhq-com/security/linklyhq-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linklyhq-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linklyhq-com/security/linklyhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linklyhq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linklyhq.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/linkly-hq/linkly-claude-plugin
created: '2026-11-17'
description: Linkly provides a free URL shortener and link tracking platform for teams, offering branded short links, QR codes, geo‑redirects, and retargeting pixels. Trusted by over 380,000 teams, it enables detailed analytics without requiring a credit card.
image: https://linklyhq.com/api/og?title=Short%20links%20that%20track%20every%20click&subtitle=Branded%20links%2C%20QR%20codes%20and%20live%20click%20analytics.&visual=link
json_schemas:
- name: Domain
  property_count: 2
  slug: linklyhq-com-domain
- name: Link
  property_count: 48
  slug: linklyhq-com-link
- name: Rule
  property_count: 4
  slug: linklyhq-com-rule
jsonld:
- class_count: 25
  name: Linklyhq Com Context
  property_count: 100
  slug: linklyhq-com-context
layout: provider
modified: '2026-11-17'
name: Linkly
nav: Providers
network: true
overview: 'Linkly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Clicks API, Conversions API, Domains API, and 3 more. Tagged areas include URL Shorteners, Link Tracking, Analytics, Branded Links, and QR Codes.


  The Linkly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Linkly''s developer surface includes CLI, support, pricing, changelog, engineering blog, API reference, authentication, and 27 more developer resources.'
plans:
- name: Linkly Plans Pricing
  plan_count: 5
  slug: linklyhq-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 122
  extends:
  - spectral:oas
  name: Linkly API Rules
  rule_count: 81
  severity_counts:
    error: 74
    hint: 0
    info: 1
    warn: 6
  slug: linklyhq-com-rules
score:
  band: strong
  composite: 62.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/linklyhq-com/linklyhq-com-2026-12-08T224838.png
security:
- kind: authentication
  name: Linkly Authentication
  slug: linklyhq-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Linkly Domain Security
  slug: linklyhq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Linkly Vulnerability Disclosure
  slug: linklyhq-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Linkly Trust Center
  slug: linklyhq-com-trust-center
  summary_line: PCI DSS, GDPR
skill_count: 2
skills:
- name: linklyhq-com-create-or-update-link
  slug: linklyhq-com-create-or-update-link
  url: https://artifacts.apis.io/linklyhq-com/skills/linklyhq-com-create-or-update-link.md
- name: linklyhq-com-manage-link-webhooks
  slug: linklyhq-com-manage-link-webhooks
  url: https://artifacts.apis.io/linklyhq-com/skills/linklyhq-com-manage-link-webhooks.md
slug: linklyhq-com
tags:
- URL Shorteners
- Link Tracking
- Analytics
- Branded Links
- QR Codes
- Company
website: https://linklyhq.com/
---
