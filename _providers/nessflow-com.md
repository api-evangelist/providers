---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 2
  name: NessFlow Agentic Access
  operation_count: 51
  slug: nessflow-com-agentic-access
  summary_line: 51 operations · 20 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.nessflow.com/v1
  baseurl_source: declared
  description: The token, its team, its plan and its consumption.
  name: NessFlow Account API
  slug: nessflow-com-account-api
- baseURL: https://api.nessflow.com/v1
  baseurl_source: declared
  description: Reusable crawl configurations and their schedule.
  name: NessFlow Campaigns API
  slug: nessflow-com-campaigns-api
- baseURL: https://api.nessflow.com/v1
  baseurl_source: declared
  description: Crawl runs and their results, issues and pages.
  name: NessFlow Crawls API
  slug: nessflow-com-crawls-api
- baseURL: https://api.nessflow.com/v1
  baseurl_source: declared
  description: PDF reports and Excel workbooks of a crawl, generated asynchronously.
  name: NessFlow Exports API
  slug: nessflow-com-exports-api
- baseURL: https://api.nessflow.com/v1
  baseurl_source: declared
  description: Modules outside the health score (rankings, Search Console, backlinks, security, logs). They carry trends, never a score.
  name: NessFlow Modules API
  slug: nessflow-com-modules-api
- baseURL: https://api.nessflow.com/v1
  baseurl_source: declared
  description: Projects (sites followed over time) and their health scorecard.
  name: NessFlow Projects API
  slug: nessflow-com-projects-api
- baseURL: https://api.nessflow.com/v1
  baseurl_source: declared
  description: AI recommendations, global and per page.
  name: NessFlow Recommendations API
  slug: nessflow-com-recommendations-api
- baseURL: https://api.nessflow.com/v1
  baseurl_source: declared
  description: Signed outbound events (crawl finished, export ready, recommendations ready, signal detected). Managed by team owners and admins.
  name: NessFlow Webhooks API
  slug: nessflow-com-webhooks-api
artifact_total: 27
asyncapis:
- description: ''
  name: Nessflow Com Webhooks
  slug: nessflow-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/nessflow-com/capabilities/nessflow-com-capability-edges.yml
  title: NessFlow Business Capability Map
  type: CapabilityMap
  url: capabilities/nessflow-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nessflow-com/agentic-access/nessflow-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nessflow-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nessflow-com/plans/nessflow-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nessflow-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nessflow-com/rules/nessflow-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nessflow-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nessflow-com/json-ld/nessflow-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nessflow-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nessflow-com/vocabulary/nessflow-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nessflow-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nessflow-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nessflow-com/asyncapi/nessflow-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nessflow-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nessflow-com/data-model/nessflow-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nessflow-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/nessflow-com/changelog/nessflow-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nessflow-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/nessflow-com/conventions/nessflow-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nessflow-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/nessflow-com/conventions/nessflow-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nessflow-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nessflow-com/authentication/nessflow-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nessflow-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/nessflow-com/errors/nessflow-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nessflow-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nessflow-com/conformance/nessflow-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nessflow-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nessflow-com/llms/nessflow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nessflow-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/nessflow-com/well-known/nessflow-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nessflow-com-security.txt
- group: agent
  href: https://artifacts.apis.io/nessflow-com/well-known/nessflow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nessflow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nessflow-com/hosts/nessflow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nessflow-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://nessflow.com/fr/developpeurs/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nessflow.com/fr/mentions-legales
- group: auth
  title: ''
  type: Security
  url: https://nessflow.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nessflow.com/fr/confidentialite
- group: commercial
  title: ''
  type: Pricing
  url: https://nessflow.com/en/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://nessflow.com/en/press
- group: start
  title: ''
  type: Login
  url: https://nessflow.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NessFlow
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nessflow.com/en/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://nessflow.com/fr/changelog
- group: company
  title: ''
  type: Blog
  url: https://nessflow.com/fr/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://nessflow.com/en/developers/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://nessflow.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/nessflow-com/security/nessflow-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nessflow-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nessflow-com/security/nessflow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nessflow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nessflow.com/
created: '2026-11-19'
description: NessFlow provides tools to measure and improve your online visibility across search engines and AI-powered answer platforms such as ChatGPT, Gemini, and Perplexity. It offers sovereign crawling logs, SEO analytics, and proof‑carrying metrics to help businesses understand and enhance their presence in both traditional search results and emerging AI-driven content retrieval.
image: https://nessflow.com/og/home-fr-fr.png
json_schemas:
- name: AccessibilityReport
  property_count: 23
  slug: nessflow-com-accessibility-report
- name: Crawl
  property_count: 18
  slug: nessflow-com-crawl
- name: EeatReport
  property_count: 22
  slug: nessflow-com-eeat-report
- name: Positions
  property_count: 9
  slug: nessflow-com-positions
- name: SearchConsole
  property_count: 5
  slug: nessflow-com-search-console
- name: Security
  property_count: 7
  slug: nessflow-com-security
jsonld:
- class_count: 53
  name: Nessflow Com Context
  property_count: 217
  slug: nessflow-com-context
layout: provider
modified: '2026-11-19'
name: NessFlow
nav: Providers
network: true
overview: 'NessFlow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Campaigns API, Crawls API, and 5 more. Tagged areas include Company, SEO, Artificial Intelligence, Analytics, and Visibility.


  The NessFlow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NessFlow''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, API reference, and 29 more developer resources.'
plans:
- name: NessFlow Plans Pricing
  plan_count: 4
  slug: nessflow-com-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: NessFlow API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 4
  slug: nessflow-com-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.9
    developer_ergonomics: 43.6
    discoverability: 85.7
    operational_transparency: 35.7
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NessFlow Authentication
  slug: nessflow-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: NessFlow Domain Security
  slug: nessflow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: NessFlow Vulnerability Disclosure
  slug: nessflow-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: nessflow-com-create-and-test-webhook
  slug: nessflow-com-create-and-test-webhook
  url: https://artifacts.apis.io/nessflow-com/skills/nessflow-com-create-and-test-webhook.md
- name: nessflow-com-create-project
  slug: nessflow-com-create-project
  url: https://artifacts.apis.io/nessflow-com/skills/nessflow-com-create-project.md
- name: nessflow-com-export-crawl
  slug: nessflow-com-export-crawl
  url: https://artifacts.apis.io/nessflow-com/skills/nessflow-com-export-crawl.md
- name: nessflow-com-manage-campaigns
  slug: nessflow-com-manage-campaigns
  url: https://artifacts.apis.io/nessflow-com/skills/nessflow-com-manage-campaigns.md
- name: nessflow-com-track-keywords
  slug: nessflow-com-track-keywords
  url: https://artifacts.apis.io/nessflow-com/skills/nessflow-com-track-keywords.md
slug: nessflow-com
tags:
- Company
- SEO
- Artificial Intelligence
- Analytics
- Visibility
website: https://nessflow.com/
---
