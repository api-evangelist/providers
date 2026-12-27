---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ziff-davis-enterprise/plans/ziff-davis-enterprise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ziff-davis-enterprise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ziff-davis-enterprise/rate-limits/ziff-davis-enterprise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ziff-davis-enterprise-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/ziff-davis-enterprise/security/ziff-davis-enterprise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ziff-davis-enterprise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ziff-davis-enterprise/security/ziff-davis-enterprise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ziff-davis-enterprise-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ziff-davis-enterprise/security/ziff-davis-enterprise-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ziff-davis-enterprise-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ziff-davis-enterprise/conformance/ziff-davis-enterprise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ziff-davis-enterprise-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ziff-davis-enterprise/conformance/ziff-davis-enterprise-conformance.yml
  title: ''
  type: Compliance
  url: conformance/ziff-davis-enterprise-conformance.yml
- group: build
  href: https://artifacts.apis.io/ziff-davis-enterprise/packages/ziff-davis-enterprise-packages.yml
  title: ''
  type: Packages
  url: packages/ziff-davis-enterprise-packages.yml
- group: agent
  href: https://artifacts.apis.io/ziff-davis-enterprise/llms/ziff-davis-enterprise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ziff-davis-enterprise-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.ziffdavis.com
- group: company
  title: ''
  type: Blog
  url: https://www.ziffdavis.com/about/news
- group: operate
  title: ''
  type: Support
  url: https://www.ziffdavis.com/about/contacts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ziffdavis.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ziffdavis.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ziffdavis
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ziff-davis-inc
- group: commercial
  href: https://artifacts.apis.io/ziff-davis-enterprise/terms/ziff-davis-enterprise-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ziff-davis-enterprise-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ziff-davis-enterprise/privacy/ziff-davis-enterprise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ziff-davis-enterprise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ziff-davis-enterprise/eligibility/ziff-davis-enterprise-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ziff-davis-enterprise-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ziff-davis-enterprise/ai-preferences/ziff-davis-enterprise-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ziff-davis-enterprise-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ziff-davis-enterprise/data-license/ziff-davis-enterprise-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ziff-davis-enterprise-data-license.yml
coverage:
  checked: '2026-08-13'
  detail: Ziff Davis, Inc. is the publicly traded parent of a portfolio of consumer and B2B media brands and ships no API of its own — the corporate WordPress site returns 404 for /openapi.json, /graphql, /mcp, /llms.txt and every /.well-known/ path, and its only machine surface, the WordPress REST root at /wp-json/, answers 401 to anonymous callers.
  evidence:
  - status: 404
    url: https://www.ziffdavis.com/openapi.json
  - status: 404
    url: https://www.ziffdavis.com/graphql
  - status: 404
    url: https://www.ziffdavis.com/.well-known/api-catalog
  - status: 404
    url: https://www.ziffdavis.com/llms.txt
  - status: 401
    url: https://www.ziffdavis.com/wp-json/
  - status: 200
    url: https://www.ziffdavis.com/page-sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Ziff Davis (Nasdaq: ZD) is a vertically focused digital media and internet company whose portfolio includes leading brands across technology, entertainment, shopping, health, cybersecurity, and marketing technology. Its brands include PCMag, Mashable, IGN, Lifehacker, RetailMeNot, Spiceworks, Everyday Health, IPVanish, Ookla (Speedtest), FullContact, and iContact, among others. The company operates a portfolio of advertising, subscription, and performance-marketing businesses rather than a single first-party public API product. This API Evangelist profile was surfaced as an Insight Partners portfolio lead; a public web crawl of the corporate site found an active investor-relations, newsroom, brands, privacy, and terms surface but no developer portal, API reference, or published API specification at the corporate (ziffdavis.com) level. A second enrichment pass on 2026-08-13 ran full contract discovery against www.ziffdavis.com — OpenAPI, Swagger, GraphQL, MCP, llms.txt and every
  /.well-known/ path returned 404, and the WordPress REST root returned 401 — confirming the absence, while surfacing three real corporate programs: a Bugcrowd-hosted Responsible Vulnerability Disclosure Program, a published data-protection compliance program (Data Privacy Framework self-certification for 32 named group entities, GDPR DPAs, CCPA request metrics, EU DSA statement, NIST SP 800-88 vendor security exhibit), and five first-party PHP packages in the ziffdavis Packagist namespace — none of which is an API client library. Ziff Davis brands with their own API surfaces are profiled as separate entries.'
image: https://www.ziffdavis.com/wp-content/uploads/2021/09/Ziff-Davis_Blue.png
layout: provider
modified: '2026-08-13'
name: Ziff Davis Enterprise
nav: Providers
network: true
overview: 'Ziff Davis Enterprise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Media, Internet, Publishing, and Cybersecurity.


  Ziff Davis Enterprise''s developer surface includes engineering blog, support, and 19 more developer resources.'
plans:
- name: Ziff Davis Enterprise Plans Pricing
  plan_count: 0
  slug: ziff-davis-enterprise-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Ziff Davis Enterprise Rate Limits
  slug: ziff-davis-enterprise-rate-limits
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 17.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.32
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 20.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa-cpra
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ziff-davis-enterprise/ziff-davis-enterprise-2026-09-02T171735.png
security:
- kind: domain-security
  name: Ziff Davis Enterprise Domain Security
  slug: ziff-davis-enterprise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ziff Davis Enterprise Vulnerability Disclosure
  slug: ziff-davis-enterprise-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: ziff-davis-enterprise
tags:
- Company
- Digital Media
- Internet
- Publishing
- Cybersecurity
- Marketing Technology
- Technology
- Publicly Traded
website: https://www.ziffdavis.com
---
