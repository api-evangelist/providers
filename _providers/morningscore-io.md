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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 1
  name: Morningscore Agentic Access
  operation_count: 72
  slug: morningscore-io-agentic-access
  summary_line: 72 operations · 30 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: Monitor Google AI search visibility and tracked prompts. Use these endpoints to read GEO score data, list prompt folders, inspect tracker summaries, fetch prompt suggestions, and manage tracked prompt
  name: Morningscore AI API
  slug: morningscore-io-ai-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: 'Manage and discover competitors for a domain: list saved competitors with optional SEO, link, and GEO metrics, fetch suggestions, add a competitor hostname, or remove one by global domain identifier.'
  name: Morningscore Competitors API
  slug: morningscore-io-competitors-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: 'Manage domains on the authenticated account: list registered sites, add or remove domains, poll activation status after adding a domain, read the website summary, and read domain-level metrics includi'
  name: Morningscore Domains API
  slug: morningscore-io-domains-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: Read and generate six-pillar GEO Health reports for a domain. GET returns allowlisted report data when available; POST starts manual generation subject to the 24-hour cooldown.
  name: Morningscore Geo Health API
  slug: morningscore-io-geohealth-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: Analyze onsite SEO health for a domain. This group covers indexed pages, issue lists, AI fix suggestions, crawler IPs, and overall health summaries.
  name: Morningscore Health API
  slug: morningscore-io-health-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: 'Work with keyword visibility data for a domain: list ranking and tracked keywords, inspect single-keyword metrics, compare competitor overlap, research keyword ideas, read cached Google SERP results, '
  name: Morningscore Keywords API
  slug: morningscore-io-keywords-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: Retrieve backlink data for a domain, including all, newly discovered, and lost links.
  name: Morningscore Links API
  slug: morningscore-io-links-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: 'Manage SEO missions for a domain: list current, completed, and archived missions, create new missions, and archive, unarchive, or delete them.'
  name: Morningscore Missions API
  slug: morningscore-io-missions-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: The msChat API from Morningscore — 9 operation(s) for mschat.
  name: Morningscore Ms Chat API
  slug: morningscore-io-mschat-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: Supporting API utilities, including current credit usage and limits for feature-specific quotas.
  name: Morningscore Other API
  slug: morningscore-io-other-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: 'Optimize any existing landing page to increase odds of ranking in search and AI. Provide HTML and other optional parameters and receive fully optimized HTML. Can take up to 30 minutes per page. Heavy '
  name: Morningscore Page Booster API
  slug: morningscore-io-pagebooster-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: The reports API from Morningscore — 1 operation(s) for reports.
  name: Morningscore Reports API
  slug: morningscore-io-reports-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: 'Read live Google Search Console performance for a domain through the account''s own GSC connection: every query with clicks, impressions, CTR and average position, including long-tail queries with zero'
  name: Morningscore Search Console API
  slug: morningscore-io-searchconsole-api
- baseURL: https://api.morningscore.io
  baseurl_source: declared
  description: Generate and retrieve AI-written articles for a domain. Use the returned article ID to poll or fetch generated content.
  name: Morningscore Writer API
  slug: morningscore-io-writer-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/morningscore-io/capabilities/morningscore-io-capability-edges.yml
  title: Morningscore Business Capability Map
  type: CapabilityMap
  url: capabilities/morningscore-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/morningscore-io/agentic-access/morningscore-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/morningscore-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/morningscore-io/plans/morningscore-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/morningscore-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/morningscore-io/rules/morningscore-io-rules.yml
  title: ''
  type: Spectral
  url: rules/morningscore-io-rules.yml
- group: design
  href: https://artifacts.apis.io/morningscore-io/json-ld/morningscore-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/morningscore-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/morningscore-io/vocabulary/morningscore-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/morningscore-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/morningscore-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/morningscore-io/data-model/morningscore-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/morningscore-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/morningscore-io/errors/morningscore-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/morningscore-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/morningscore-io/conformance/morningscore-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/morningscore-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/morningscore-io/well-known/morningscore-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/morningscore-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/morningscore-io/hosts/morningscore-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/morningscore-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/morningscore-io/vendors/morningscore-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/morningscore-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://morningscore.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://morningscore.io/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://morningscore.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.morningscore.io/login
- group: other
  title: ''
  type: Leadership
  url: https://morningscore.io/team/emil-olsen/
- group: company
  title: ''
  type: Blog
  url: https://morningscore.io/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.morningscore.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/morningscore
- group: auth
  href: https://artifacts.apis.io/morningscore-io/authentication/morningscore-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/morningscore-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/morningscore-io/security/morningscore-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morningscore-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://morningscore.io/
created: '2026-11-19'
description: Morningscore provides an SEO and growth platform that helps businesses improve their visibility on Google and AI-driven search. Founded in 2018 in Odense, Denmark, the company offers tools for SEO, GEO targeting, and automated growth assistance, serving over 4,000 customers with a 14‑day free trial. Their platform integrates with Google and ChatGPT to deliver actionable insights and hands‑on support.
image: https://morningscore.io/wp-content/uploads/2023/05/morningscore-seo-tool-2023.png
jsonld:
- class_count: 3
  name: Morningscore Io Context
  property_count: 3
  slug: morningscore-io-context
layout: provider
modified: '2026-11-19'
name: Morningscore
nav: Providers
network: true
overview: 'Morningscore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including AI API, Competitors API, Domains API, and 11 more. Tagged areas include SEO, Marketing, Growth, Artificial Intelligence, and Denmark.


  The Morningscore catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Morningscore''s developer surface includes pricing, engineering blog, documentation, authentication, and 20 more developer resources.'
plans:
- name: Morningscore Plans Pricing
  plan_count: 4
  slug: morningscore-io-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Morningscore API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 5
  slug: morningscore-io-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.99
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.3
    developer_ergonomics: 25.0
    discoverability: 78.6
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 44.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Morningscore Authentication
  slug: morningscore-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Morningscore Domain Security
  slug: morningscore-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: morningscore-io-add-and-view-domain
  slug: morningscore-io-add-and-view-domain
  url: https://artifacts.apis.io/morningscore-io/skills/morningscore-io-add-and-view-domain.md
- name: morningscore-io-create-mission-with-check
  slug: morningscore-io-create-mission-with-check
  url: https://artifacts.apis.io/morningscore-io/skills/morningscore-io-create-mission-with-check.md
- name: morningscore-io-geo-health-report
  slug: morningscore-io-geo-health-report
  url: https://artifacts.apis.io/morningscore-io/skills/morningscore-io-geo-health-report.md
- name: morningscore-io-ignore-all-issues
  slug: morningscore-io-ignore-all-issues
  url: https://artifacts.apis.io/morningscore-io/skills/morningscore-io-ignore-all-issues.md
slug: morningscore-io
tags:
- SEO
- Marketing
- Growth
- Artificial Intelligence
- Denmark
website: https://morningscore.io/
---
