---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: We > Ultrarich Agentic Access
  operation_count: 6
  slug: wegtultrarich-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Hosted, no-auth Model Context Protocol server (Streamable HTTP) exposing the same five wealth computations as agent tools with published JSON Schema inputs. Answers protocol revisions 2025-03-26 throu
  name: We > Ultrarich MCP Server
  slug: wegtultrarich-mcp-server
- baseURL: https://api.wegtultrarich.org/v1
  baseurl_source: declared
  description: Compare any wealth expression for two wealths ('yours' and 'theirs') in a single call — get both results as well as the ratio between them.
  name: We > Ultrarich Comparison API
  phrasing_intents:
  - id: comparison
    intent: Compare my wealth to the ultrarich
    question: How long would my daily spending last compared to the ultrarich?
  phrasing_ops: 1
  slug: wegtultrarich-comparison-api
- baseURL: https://api.wegtultrarich.org/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Discover (list) the available endpoints.
  name: We > Ultrarich Discovery API
  phrasing_intents:
  - id: expressions
    intent: List the endpoints of the wealth expressions
    question: Which endpoints does the wealth expressions API expose?
  phrasing_ops: 1
  slug: wegtultrarich-discovery-api
- baseURL: https://api.wegtultrarich.org/v1
  baseurl_source: declared
  description: Express a single wealth through one of four lenses (daily spending, physical size, purchasing power, or compound interest).
  name: We > Ultrarich Wealth Expression API
  phrasing_intents:
  - id: durationOfDailySpend
    intent: See how long a wealth would last at a daily spend
    question: How long would a billionaire's wealth last if they spent $10,000 a day?
  - id: heightOfMoneyStack
    intent: Stack a wealth in a given money type
    question: How tall would a stack of $100 million in hundred-dollar bills be?
  - id: numberOfItems
    intent: See how many items a wealth could buy
    question: How many fancy coffees could a billionaire afford?
  - id: growthOfCompoundInterest
    intent: Project compound interest growth over time
    question: How much would $1 million grow to at 7% compounded monthly over 30 years?
  phrasing_ops: 4
  slug: wegtultrarich-wealth-expression-api
arazzos:
- description: Discover the available wealth expressions, run a direction-aware them-vs-you comparison, then add a purchasing-power lens on the ultrarich side — the three calls behind a quotable inequality briefing.
  name: We > Ultrarich — wealth inequality briefing
  slug: wegtultrarich-wealth-inequality-briefing
artifact_total: 27
collections:
- collection_type: open
  name: We > Ultrarich Comparison API
  slug: open-wegtultrarich-comparison-api
- collection_type: open
  name: We > Ultrarich Discovery API
  slug: open-wegtultrarich-discovery-api
- collection_type: open
  name: We > Ultrarich Wealth Expression API
  slug: open-wegtultrarich-wealth-expression-api
common:
- group: commercial
  href: https://artifacts.apis.io/wegtultrarich/plans/wegtultrarich-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wegtultrarich-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wegtultrarich/mcp/wegtultrarich-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wegtultrarich-mcp.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://wegtultrarich.instatus.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://wegtultrarich.org/pricing.html
- group: other
  href: https://artifacts.apis.io/wegtultrarich/overlays/wegtultrarich-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wegtultrarich-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://wegtultrarich.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.wegtultrarich.org/
- group: docs
  title: ''
  type: Documentation
  url: https://api.wegtultrarich.org/README.md
- group: docs
  title: ''
  type: APIReference
  url: https://api.wegtultrarich.org/openapi.yaml
- group: start
  title: ''
  type: GettingStarted
  url: https://api.wegtultrarich.org/README.md#quick-start
- group: operate
  title: ''
  type: Support
  url: https://wegtultrarich.org/faq.html
- group: operate
  title: ''
  type: FAQ
  url: https://wegtultrarich.org/faq.html
- group: company
  title: ''
  type: About
  url: https://wegtultrarich.org/about.html
- group: operate
  title: ''
  type: Contact
  url: https://wegtultrarich.org/partners.html
- group: build
  title: We > Ultrarich public Postman workspace
  type: Postman
  url: https://www.postman.com/wegtultrarich/we-ultrarich-extreme-wealth-api-mcp-server/collection/kcacxo9/start-here-four-ways-to-understand-extreme-wealth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wegtultrarich.org/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wegtultrarich.org/privacy-policy.html
- group: commercial
  title: ''
  type: License
  url: https://wegtultrarich.org/LICENSE.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://wegtultrarich.org/CHANGELOG.md
- group: operate
  href: https://artifacts.apis.io/wegtultrarich/changelog/wegtultrarich-changelog.yml
  title: Structured changelog
  type: ChangeLog
  url: changelog/wegtultrarich-changelog.yml
- group: design
  href: https://artifacts.apis.io/wegtultrarich/lifecycle/wegtultrarich-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wegtultrarich-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://wegtultrarich.org/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/wegtultrarich/security/wegtultrarich-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wegtultrarich-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: SecurityTxt
  url: https://api.wegtultrarich.org/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/wegtultrarich/security/wegtultrarich-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wegtultrarich-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/wegtultrarich/well-known/wegtultrarich-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wegtultrarich-well-known.yml
- group: auth
  href: https://artifacts.apis.io/wegtultrarich/authentication/wegtultrarich-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wegtultrarich-authentication.yml
- group: design
  href: https://artifacts.apis.io/wegtultrarich/conventions/wegtultrarich-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wegtultrarich-conventions.yml
- group: design
  href: https://artifacts.apis.io/wegtultrarich/conventions/wegtultrarich-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wegtultrarich-conventions.yml
- group: design
  href: https://artifacts.apis.io/wegtultrarich/errors/wegtultrarich-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wegtultrarich-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/wegtultrarich/rate-limits/wegtultrarich-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wegtultrarich-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wegtultrarich/conformance/wegtultrarich-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wegtultrarich-conformance.yml
- group: design
  href: https://artifacts.apis.io/wegtultrarich/vocabulary/wegtultrarich-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wegtultrarich-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wegtultrarich/data-model/wegtultrarich-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wegtultrarich-data-model.yml
- group: build
  href: https://artifacts.apis.io/wegtultrarich/packages/wegtultrarich-packages.yml
  title: ''
  type: Packages
  url: packages/wegtultrarich-packages.yml
- group: design
  href: https://artifacts.apis.io/wegtultrarich/rules/wegtultrarich-spectral.yaml
  title: Provider Spectral governance ruleset
  type: Rules
  url: rules/wegtultrarich-spectral.yaml
- group: agent
  href: https://artifacts.apis.io/wegtultrarich/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/wegtultrarich/skills/wegtultrarich-agent-prompt.md
  title: ''
  type: AgentPrompt
  url: skills/wegtultrarich-agent-prompt.md
- group: agent
  href: https://artifacts.apis.io/wegtultrarich/agentic-access/wegtultrarich-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wegtultrarich-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/wegtultrarich/llms/wegtultrarich-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wegtultrarich-llms.txt
- group: agent
  title: llms.txt
  type: LLMsTxt
  url: https://wegtultrarich.org/llms.txt
- group: agent
  title: llms-full.txt
  type: LLMsTxt
  url: https://wegtultrarich.org/llms-full.txt
- group: other
  title: ''
  type: APIsJSON
  url: https://api.wegtultrarich.org/apis.json
- group: commercial
  href: https://artifacts.apis.io/wegtultrarich/terms/wegtultrarich-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wegtultrarich-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wegtultrarich/privacy/wegtultrarich-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wegtultrarich-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wegtultrarich/eligibility/wegtultrarich-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wegtultrarich-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wegtultrarich/ai-preferences/wegtultrarich-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wegtultrarich-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wegtultrarich/data-license/wegtultrarich-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wegtultrarich-data-license.yml
created: '2026-07-25'
description: 'A free, non-commercial tool and public API that visualize extreme wealth inequality by comparing any wealth to ultrarich/billionaire/trillionaire wealth through four lenses: Duration Of Daily Spend, Height Of Stacked Money, Number Of Items Paid For, and Growth Of Compound Interest. All comparisons are deterministic arithmetic returning ready-to-quote figures, sentences, and them-vs-you ratios; no user data is collected. The surface is agent-native: a no-auth OpenAPI 3.0.4 REST API, a hosted Streamable-HTTP MCP server exposing the same five computations as tools, llms.txt and llms-full.txt, a published agent prompt, an APIs.json 0.21 index, and the Spectral ruleset the spec is linted against. Published by Blonde Rocket Scientist LLC; results are licensed CC BY 4.0 with a required attribution string.'
examples:
- key_count: 2
  name: We > Ultrarich Comparison Durationofdailyspend Example
  slug: wegtultrarich-comparison-durationOfDailySpend-example
- key_count: 2
  name: We > Ultrarich Comparison Example
  slug: wegtultrarich-comparison-example
- key_count: 2
  name: We > Ultrarich Durationofdailyspend Example
  slug: wegtultrarich-durationOfDailySpend-example
- key_count: 2
  name: We > Ultrarich Error 400 Example
  slug: wegtultrarich-error-400-example
- key_count: 2
  name: We > Ultrarich Expressions Example
  slug: wegtultrarich-expressions-example
- key_count: 2
  name: We > Ultrarich Growthofcompoundinterest Example
  slug: wegtultrarich-growthOfCompoundInterest-example
- key_count: 2
  name: We > Ultrarich Heightofmoneystack Example
  slug: wegtultrarich-heightOfMoneyStack-example
- key_count: 2
  name: We > Ultrarich Numberofitems Example
  slug: wegtultrarich-numberOfItems-example
finops:
- has_sources: true
  method: derived
  name: We > Ultrarich Finops
  primary_unit: ''
  service_category: ''
  slug: wegtultrarich-finops
  template: true
image: https://wegtultrarich.org/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.wegtultrarich.org over streamable HTTP; 5 tools listed.
  name: We > Ultrarich MCP Server
  slug: org-wegtultrarich-mcp
modified: '2026-08-09'
name: We > Ultrarich
nav: Providers
network: true
overview: 'We > Ultrarich publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including MCP Server, Comparison API, Discovery API, and 1 more. Tagged areas include wealth inequality, economic inequality, Economics, Education, and Journalism.


  The We > Ultrarich catalog on APIs.io includes 1 Spectral governance ruleset.


  We > Ultrarich''s developer surface includes pricing, documentation, API reference, getting-started guide, support, FAQ, changelog, and 41 more developer resources.'
plans:
- name: We > Ultrarich Plans Pricing
  plan_count: 1
  slug: wegtultrarich-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: We > Ultrarich Rate Limits
  slug: wegtultrarich-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: We > Ultrarich — spectral rules
  rule_count: 9
  severity_counts:
    error: 13
    hint: 0
    info: 0
    warn: 2
  slug: wegtultrarich-spectral
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 18.4
      score: 29.8
      weight: 0.15
    base: 56.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.27
  coverage:
    artifact_dirs: 37
    catalog_earned: 62.0
    catalog_earned_first_party: 20.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 19.7
    contract_quality: 61.5
    developer_ergonomics: 59.9
    discoverability: 91.7
    operational_transparency: 47.6
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/wegtultrarich/wegtultrarich-2026-08-17T082904.png
security:
- kind: authentication
  name: We > Ultrarich Authentication
  slug: wegtultrarich-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: We > Ultrarich Domain Security
  slug: wegtultrarich-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: We > Ultrarich Vulnerability Disclosure
  slug: wegtultrarich-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: Make a single sum of money tangible
  slug: wegtultrarich-make-a-sum-tangible
  url: https://artifacts.apis.io/wegtultrarich/skills/wegtultrarich-make-a-sum-tangible.md
- name: Compare a person's wealth against ultrarich wealth
  slug: wegtultrarich-them-vs-you-comparison
  url: https://artifacts.apis.io/wegtultrarich/skills/wegtultrarich-them-vs-you-comparison.md
slug: wegtultrarich
tags:
- wealth inequality
- economic inequality
- Economics
- Education
- Journalism
- Open Data
- Comparison
- MCP
- Agents
website: https://wegtultrarich.org/
---
