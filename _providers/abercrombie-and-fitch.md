---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 15
common:
- group: auth
  href: https://artifacts.apis.io/abercrombie-and-fitch/security/abercrombie-and-fitch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abercrombie-and-fitch-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AbercrombieAndFitch
- group: company
  title: ''
  type: Website
  url: https://www.abercrombie.com/
- group: start
  title: ''
  type: Portal
  url: https://corporate.abercrombie.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corporate.abercrombie.com/privacy-notice/
- group: company
  title: ''
  type: Blog
  url: https://corporate.abercrombie.com/news/the-journal/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://corporate.abercrombie.com/news/press-releases/
- group: operate
  title: ''
  type: Contact
  url: https://corporate.abercrombie.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abercrombie.com/shop/CustomerService?pageName=site-use&textKey=LEGAL_SITE_USE&storeId=10051&catalogId=10901&langId=-1
- group: auth
  href: https://artifacts.apis.io/abercrombie-and-fitch/security/abercrombie-and-fitch-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/abercrombie-and-fitch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/abercrombie-and-fitch/security/abercrombie-and-fitch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/abercrombie-and-fitch-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/abercrombie-and-fitch/well-known/abercrombie-and-fitch-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/abercrombie-and-fitch-well-known.yml
- group: agent
  href: https://artifacts.apis.io/abercrombie-and-fitch/llms/abercrombie-and-fitch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abercrombie-and-fitch-llms.txt
coverage:
  checked: '2026-08-29'
  detail: Abercrombie & Fitch runs a real corporate API gateway at api.anfcorp.com, but it answers a JSON 404 envelope on every anonymous path and the company publishes no developer portal, reference, spec or SDK anywhere — B2B integration is EDI trading-partner onboarding and affiliate networks, not a developer program.
  evidence:
  - status: 404
    url: https://api.anfcorp.com/openapi.json
  - status: 404
    url: https://corporate.abercrombie.com/llms.txt
  - status: 200
    url: https://api.github.com/orgs/AbercrombieAndFitch/repos
  reason: no-developer-program
  state: none
created: '2024-01-15'
description: Abercrombie & Fitch is a global specialty retailer of casual apparel, accessories, and personal care products operating multiple lifestyle brands including Abercrombie, Hollister, and Gilly Hicks. The company operates through a direct-to-consumer model with both e-commerce and physical retail stores across global markets.
features:
- description: Operates Abercrombie, Hollister, Gilly Hicks, and abercrombie kids brands across global markets
  name: Multi-Brand Retail
- description: E-commerce platform with personalized shopping experiences across web and mobile apps
  name: Digital Commerce
- description: Integrated online and in-store shopping with buy online pickup in store and ship from store capabilities
  name: Omnichannel Experience
- description: Abercrombie & Fitch rewards program for repeat customers with exclusive benefits
  name: Loyalty Program
- description: International retail presence across North America, Europe, and Asia Pacific markets
  name: Global Operations
image: /assets/icons/abercrombie-and-fitch.png
integrations:
- description: Payment processing integration with Braintree PayPal for secure transactions
  name: PayPal Braintree
- description: Website analytics and customer behavior tracking via Adobe Analytics integration
  name: Adobe Analytics
- description: Privacy and consent management integration via OneTrust platform
  name: OneTrust
- description: Affiliate marketing program integrations through major affiliate networks
  name: Affiliate Networks
layout: provider
modified: '2026-08-29'
name: Abercrombie and Fitch
nav: Providers
network: true
overview: 'Abercrombie and Fitch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Fashion, E-Commerce, Apparel, and Lifestyle.


  Abercrombie and Fitch''s developer surface includes developer portal, engineering blog, release notes, and 10 more developer resources.'
press:
- date: ''
  title: 'At #NRF2026, Abercrombie & Fitch CEO Fran Horowitz— ...'
  url: https://www.facebook.com/NationalRetailFederation/posts/at-nrf2026-abercrombie-fitch-ceo-fran-horowitzrecipient-of-nrfs-visionary-awards/1434482775385254/
- date: ''
  title: Press Release
  url: https://www.sec.gov/Archives/edgar/data/1018840/000101884026000006/q42025pressrelease.htm
- date: ''
  title: How Abercrombie & Fitch Co. Optimizes Planning with AI
  url: https://wwd.com/sourcing-journal/industry-news/webinar-how-abercrombie-fitch-co-optimizes-planning-with-ai-syrup-tech-1238832967/
- date: ''
  title: Q4 2025 Business Update Press Release
  url: https://abercrombieandfitchcompany.gcs-web.com/static-files/cab02da6-a4ab-477b-a60b-e9ef819752e7
- date: ''
  title: Inside the digital transformation of Abercrombie & Fitch
  url: https://nrf.com/blog/inside-digital-transformation-abercrombie-fitch
random_paper: 30
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 14.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abercrombie-and-fitch/abercrombie-and-fitch-2026-06-20T163159.png
security:
- kind: domain-security
  name: Abercrombie and Fitch Domain Security
  slug: abercrombie-and-fitch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Abercrombie and Fitch Vulnerability Disclosure
  slug: abercrombie-and-fitch-vulnerability-disclosure
  summary_line: Hackerone
slug: abercrombie-and-fitch
tags:
- Retail
- Fashion
- E-Commerce
- Apparel
- Lifestyle
use_cases:
- description: Partner with Abercrombie & Fitch through affiliate networks to earn commissions on referral sales
  name: Affiliate Marketing
- description: Aggregate product pricing and availability data for comparison shopping platforms
  name: Price Comparison
- description: Track brand mentions, product launches, and promotional campaigns across channels
  name: Brand Monitoring
- description: Partner integrations for supply chain, logistics, and inventory management
  name: Supply Chain Integration
website: https://www.abercrombie.com/
---
