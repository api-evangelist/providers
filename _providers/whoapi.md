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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: WhoAPI Agentic Access
  operation_count: 1
  slug: whoapi-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://api.whoapi.com/
  baseurl_source: declared
  description: A single HTTP GET endpoint (api.whoapi.com) exposing nine domain-intelligence tasks selected by the `r` query parameter — whois, taken (availability), cert (SSL), domainscore and domainscore-check, em
  name: WhoAPI Domain Intelligence API
  phrasing_intents:
  - id: queryWhoAPI
    intent: Run a domain intelligence task
    question: How do I check whether a domain is taken?
  phrasing_ops: 1
  slug: whoapi-domain-intelligence-api
artifact_total: 13
asyncapis:
- description: ''
  name: Whoapi Webhooks
  slug: whoapi-webhooks
collections:
- collection_type: open
  name: WhoAPI Domain Intelligence API
  slug: open-whoapi-domain-intelligence-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://whoapi.com/blog/feed/
- group: agent
  href: https://artifacts.apis.io/whoapi/agentic-access/whoapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/whoapi-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/whoapi/mcp/whoapi-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/whoapi-mcp.yml
- group: other
  href: https://artifacts.apis.io/whoapi/overlays/whoapi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/whoapi-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/whoapi/security/whoapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whoapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whoapi.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://whoapi.com/api-documentation/
- group: docs
  title: ''
  type: Documentation
  url: https://whoapi.com/api-documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://whoapi.com/api-documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://whoapi.com/code-examples/
- group: company
  title: ''
  type: Blog
  url: https://whoapi.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://whoapi.com/whois-api-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://my.whoapi.com/user/signup
- group: start
  title: ''
  type: Login
  url: https://my.whoapi.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whoapi.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.whoapi.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whoapi
- group: build
  href: https://artifacts.apis.io/whoapi/packages/whoapi-packages.yml
  title: ''
  type: Packages
  url: packages/whoapi-packages.yml
- group: build
  href: https://artifacts.apis.io/whoapi/packages/whoapi-packages.yml
  title: ''
  type: SDKs
  url: packages/whoapi-packages.yml
- group: build
  href: https://artifacts.apis.io/whoapi/cli/whoapi-cli.yml
  title: ''
  type: CLI
  url: cli/whoapi-cli.yml
- group: auth
  href: https://artifacts.apis.io/whoapi/authentication/whoapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whoapi-authentication.yml
- group: agent
  href: https://artifacts.apis.io/whoapi/llms/whoapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whoapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/whoapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/whoapi/conformance/whoapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whoapi-conformance.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whoapi.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://whoapi.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/whoapi/plans/whoapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whoapi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/whoapi/rate-limits/whoapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/whoapi-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/whoapi/asyncapi/whoapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/whoapi-webhooks.yml
- group: build
  href: https://artifacts.apis.io/whoapi/mcp/whoapi-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/whoapi-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/whoapi/terms/whoapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/whoapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/whoapi/privacy/whoapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/whoapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/whoapi/eligibility/whoapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/whoapi-eligibility.yml
created: '2026-07-17'
description: WhoAPI (founded 2011, WhoAPI Inc.) is a domain-intelligence API company that exposes WHOIS records, real-time domain availability across hundreds of TLDs, domain age, domain reputation/score, SSL certificate inspection, email score, IP/domain blacklist checks, and website screenshots through a single key-authenticated REST endpoint (api.whoapi.com). Every request is an HTTP GET selecting a task with the `r` parameter and returning gzip-compressed JSON with a numeric `status` and human-readable `status_desc`. It serves cybersecurity teams, domain registrars, SEO agencies, and fraud-detection systems, with first-party and community SDKs for Ruby, Python, Go, and R.
finops:
- has_sources: true
  method: derived
  name: WhoAPI Finops
  primary_unit: subscription
  service_category: ''
  slug: whoapi-finops
  template: false
image: https://whoapi.com/wp-content/uploads/2024/04/API-company-illustration.svg
layout: provider
modified: '2026-10-06'
name: WhoAPI
nav: Providers
network: true
overview: 'WhoAPI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Domain Intelligence API. Tagged areas include Company, Domains, WHOIS, Domain Availability, and SSL.


  The WhoAPI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  WhoAPI''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, CLI, and 26 more developer resources.'
plans:
- name: WhoAPI Plans Pricing
  plan_count: 5
  slug: whoapi-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: WhoAPI Rate Limits
  slug: whoapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: WhoAPI API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: whoapi-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 53.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.05
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 22.1
    developer_ergonomics: 80.8
    discoverability: 66.1
    operational_transparency: 54.8
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/whoapi/whoapi-2026-08-17T082916.png
security:
- kind: authentication
  name: WhoAPI Authentication
  slug: whoapi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: WhoAPI Domain Security
  slug: whoapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Check domain availability with WhoAPI
  slug: whoapi-check-domain-availability
  url: https://artifacts.apis.io/whoapi/skills/whoapi-check-domain-availability.md
- name: Score a domain or email asynchronously with WhoAPI
  slug: whoapi-score-domain-with-webhook
  url: https://artifacts.apis.io/whoapi/skills/whoapi-score-domain-with-webhook.md
- name: Look up WHOIS records with WhoAPI
  slug: whoapi-whois-lookup
  url: https://artifacts.apis.io/whoapi/skills/whoapi-whois-lookup.md
slug: whoapi
tags:
- Company
- Domains
- WHOIS
- Domain Availability
- SSL
- Email Verification
- Blacklist
- Cybersecurity
- Domain Intelligence
- Screenshots
- Reputation
website: https://whoapi.com
---
