---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: AY Rank Agentic Access
  operation_count: 36
  slug: ayrank-com-agentic-access
  summary_line: 36 operations · 12 acting
api_count: 1
apis:
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: Check whether GPTBot, ClaudeBot, PerplexityBot and Google-Extended may crawl a site under its robots.txt.
  name: AY Rank AI crawler access API
  slug: ayrank-com-ai-crawler-access-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: The published IP ranges of AI and search crawlers, for checking server logs.
  name: AY Rank AI crawler IP ranges API
  slug: ayrank-com-ai-crawler-ip-ranges-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: The AI Overview eligibility API from AY Rank, for ai overview eligibility.
  name: AY Rank AI Overview eligibility API
  slug: ayrank-com-ai-overview-eligibility-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: Read the AI training and grounding preferences a page expresses.
  name: AY Rank AI preferences API
  slug: ayrank-com-ai-preferences-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: 'Check the status of every link on one page: broken, server error, refused, redirect or fine.'
  name: AY Rank Broken links API
  slug: ayrank-com-broken-links-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: 'List the trust signals an article shows: byline, author page, schema, dates, About and Contact links, sources. No score.'
  name: AY Rank E-E-A-T signals API
  slug: ayrank-com-e-e-a-t-signals-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: List a page's h1 to h6 headings in order, with skipped levels, empty and image-only headings flagged.
  name: AY Rank Heading outline API
  slug: ayrank-com-heading-outline-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: Check a page's hreflang set and whether its alternates link back.
  name: AY Rank Hreflang API
  slug: ayrank-com-hreflang-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: List a URL's status line and every response header, hop by hop, with the search headers explained. No score.
  name: AY Rank HTTP headers API
  slug: ayrank-com-http-headers-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: The Image alt text API from AY Rank, for image alt text.
  name: AY Rank Image alt text API
  slug: ayrank-com-image-alt-text-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: Check an IndexNow key file, then submit URLs to the IndexNow API after the key file passes.
  name: AY Rank Index Now API
  slug: ayrank-com-indexnow-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: The Internal links API from AY Rank, for internal links.
  name: AY Rank Internal links API
  slug: ayrank-com-internal-links-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: Build an llms.txt file for AI crawlers.
  name: AY Rank Llms.txt API
  slug: ayrank-com-llms-txt-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: Measure a URL's transferred and uncompressed size against Googlebot's 2 MB limit, with what sits past the cut. No score.
  name: AY Rank Page size API
  slug: ayrank-com-page-size-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: Build a robots.txt file with AI crawler rules.
  name: AY Rank Robots.txt API
  slug: ayrank-com-robots-txt-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: Test whether a crawler may fetch a URL under a site's robots.txt.
  name: AY Rank robots.txt testing API
  slug: ayrank-com-robots-txt-testing-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: Validate an XML sitemap or sitemap index and check the status of a sample of its URLs.
  name: AY Rank Sitemaps API
  slug: ayrank-com-sitemaps-api
- baseURL: https://www.ayrank.com
  baseurl_source: declared
  description: Score page titles for click-through and AI citation.
  name: AY Rank Titles API
  slug: ayrank-com-titles-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/ayrank-com/capabilities/ayrank-com-capability-edges.yml
  title: AY Rank Business Capability Map
  type: CapabilityMap
  url: capabilities/ayrank-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ayrank-com/agentic-access/ayrank-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ayrank-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ayrank-com/plans/ayrank-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ayrank-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ayrank-com/rules/ayrank-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ayrank-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ayrank-com/json-ld/ayrank-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ayrank-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ayrank-com/vocabulary/ayrank-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ayrank-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ayrank-com/data-model/ayrank-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ayrank-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ayrank-com/errors/ayrank-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ayrank-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ayrank-com/conformance/ayrank-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ayrank-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ayrank-com/llms/ayrank-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ayrank-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ayrank-com/hosts/ayrank-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ayrank-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ayrank-com/vendors/ayrank-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ayrank-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ayrank.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ayrank.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://app.ayrank.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.ayrank.com/
- group: auth
  href: https://artifacts.apis.io/ayrank-com/security/ayrank-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ayrank-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ayrank.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ayrank.com/openapi.json
created: '2026-12-02'
description: AY Rank is a specialist GEO and AI search agency that helps businesses get cited in ChatGPT, Perplexity, Gemini, and AI Overviews through LLM optimization, structured data engineering, and entity optimization. They offer generative engine optimization, AI search optimization, and SEO services to improve visibility across answer engines and large language models.
image: https://www.ayrank.com/api/og?title=GEO+Agency+%7C+Rank+in+ChatGPT+and+AI+Search&kicker=AY+Rank&variant=default
json_schemas:
- name: AiCrawlerIpRangesResponse
  property_count: 4
  slug: ayrank-com-ai-crawler-ip-ranges-response
- name: EeatCheckerResponse
  property_count: 12
  slug: ayrank-com-eeat-checker-response
- name: HreflangCheckerResponse
  property_count: 12
  slug: ayrank-com-hreflang-checker-response
- name: InternalLinkResponse
  property_count: 11
  slug: ayrank-com-internal-link-response
- name: PageSizeResponse
  property_count: 12
  slug: ayrank-com-page-size-response
- name: SitemapValidatorResponse
  property_count: 9
  slug: ayrank-com-sitemap-validator-response
jsonld:
- class_count: 39
  name: Ayrank Com Context
  property_count: 76
  slug: ayrank-com-context
layout: provider
modified: '2026-12-02'
name: AY Rank
nav: Providers
network: true
overview: 'AY Rank publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including AI crawler access API, AI crawler IP ranges API, AI Overview eligibility API, and 15 more. Tagged areas include Company, SEO, Artificial Intelligence, Geo, and Search.


  The AY Rank catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AY Rank''s developer surface includes pricing, engineering blog, documentation, and 16 more developer resources.'
plans:
- name: AY Rank Plans Pricing
  plan_count: 2
  slug: ayrank-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: AY Rank API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 4
  slug: ayrank-com-rules
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.33
  coverage:
    artifact_dirs: 22
    catalog_earned: 67.2
    catalog_earned_first_party: 8.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 66.7
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ayrank-com/ayrank-com-2026-12-08T193621.png
security:
- kind: domain-security
  name: AY Rank Domain Security
  slug: ayrank-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ayrank-com
tags:
- Company
- SEO
- Artificial Intelligence
- Geo
- Search
website: https://www.ayrank.com/
---
