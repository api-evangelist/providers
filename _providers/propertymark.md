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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/propertymark/security/propertymark-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/propertymark-vulnerability-disclosure.yml
- group: auth
  title: Vulnerability disclosure policy that Propertymark's own security.txt names as both Contact and Policy - operated by Pixl8, the agency that builds and runs the Preside CMS site (HTTP 200, 30,258 bytes on 2026-07-26)
  type: Security
  url: https://pixl8.com/en/vulnerability-disclosure-policy.html
- group: auth
  href: https://artifacts.apis.io/propertymark/security/propertymark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propertymark-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/propertymark/well-known/propertymark-well-known.yml
  title: Harvested /.well-known/ surface - security.txt is the only document published; OIDC discovery, RFC 8414 and RFC 9727 api-catalog all return HTTP 404
  type: WellKnown
  url: well-known/propertymark-well-known.yml
- group: design
  href: https://artifacts.apis.io/propertymark/conformance/propertymark-conformance.yml
  title: Measured conformance and measured absence across OpenAPI, AsyncAPI, GraphQL, OData, RESO, OAuth2/OIDC, SAML, RFC 9116 and RFC 9727
  type: Conformance
  url: conformance/propertymark-conformance.yml
- group: agent
  href: https://artifacts.apis.io/propertymark/llms/propertymark-llms.txt
  title: Generated llms.txt for Propertymark - the provider publishes none (/llms.txt returns HTTP 404)
  type: LLMsTxt
  url: llms/propertymark-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.propertymark.co.uk/
- group: company
  title: About Propertymark - formed 2017 from NAEA, ARLA, ICBA and NAVA; over 19,000 members
  type: About
  url: https://www.propertymark.co.uk/about-us.html
- group: other
  title: Propertymark Professional Standards
  type: Standards
  url: https://www.propertymark.co.uk/professional-standards.html
- group: other
  title: Propertymark rules and obligations for members
  type: Standards
  url: https://www.propertymark.co.uk/professional-standards/rules.html
- group: design
  title: Propertymark Conduct and Membership Rules (PDF, 37 pages, 672,154 bytes) - downloaded anonymously with HTTP 200 on 2026-07-26, no login and no EULA
  type: Rules
  url: https://www.propertymark.co.uk/asset/1B740FBB%2D8CC0%2D4ED4%2D8A5BD9B5D006D765/
- group: auth
  title: Client Money Protection (CMP) scheme rules
  type: Certification
  url: https://www.propertymark.co.uk/professional-standards/rules/cmp.html
- group: auth
  title: Client Money Protection scheme applications
  type: Certification
  url: https://www.propertymark.co.uk/professional-standards/cmp-applications.html
- group: other
  title: Find an Expert - public directory of Propertymark member agent branches. No documented API; the page is backed by an undocumented Preside CMS JSON endpoint (see review.yml)
  type: Directory
  url: https://www.propertymark.co.uk/find-an-expert.html
- group: company
  title: Industry Suppliers - 42 listed supplier companies including Reapit, Street, MRI Software, Dezrez, AgentOS, Coadjute and Rightmove; the only published technology route into Propertymark
  type: Partners
  url: https://www.propertymark.co.uk/membership/industry-suppliers.html
- group: other
  title: ''
  type: Membership
  url: https://www.propertymark.co.uk/membership.html
- group: start
  title: Join Propertymark - membership application for agents, not a developer signup
  type: SignUp
  url: https://www.propertymark.co.uk/membership/join.html
- group: start
  title: Member login; /members.html returns HTTP 401 anonymously, SAML SSO error page at /samlssobadrequest.html
  type: Login
  url: https://www.propertymark.co.uk/login.html
- group: other
  title: Propertymark Qualifications - the sector's specialist awarding organisation
  type: Education
  url: https://www.propertymark.co.uk/pmq.html
- group: start
  title: Propertymark Learning Learner Portal - a React SPA on an Nhost/Hasura stack; its AWS API Gateway backend returns HTTP 403 "Missing Authentication Token" anonymously
  type: Portal
  url: https://learnerportal.propertymark.co.uk/
- group: other
  title: ''
  type: Complaints
  url: https://www.propertymark.co.uk/professional-standards/complaints.html
- group: other
  title: Propertymark policy and campaigns across England, Scotland, Wales, Northern Ireland and the Channel Islands
  type: Policy
  url: https://www.propertymark.co.uk/policy.html
- group: company
  title: ''
  type: NewsAndReports
  url: https://www.propertymark.co.uk/news-reports.html
- group: company
  title: Latest news - Propertymark's running commentary and market intelligence. No RSS or Atom feed is published; /rss and /feed both resolve to the site's HTTP 404 page
  type: Blog
  url: https://www.propertymark.co.uk/news-reports/latest.html
- group: other
  title: ''
  type: Podcast
  url: https://www.propertymark.co.uk/news-reports/podcast.html
- group: operate
  title: Propertymark member helpline - the only support channel published; there is no developer support, no forum and no ticketing surface
  type: Support
  url: https://www.propertymark.co.uk/membership/helpline.html
- group: other
  title: Connect, powered by Propertymark - agent-to-agent lead referral platform run by Propertymark Connect Ltd, "supported by REACH, the growth accelerator programme of Second Century Ventures, a global technology fund backed by the National Association of REALTORS"
  type: Referrals
  url: https://www.propertymark.co.uk/advantage/connect.html
- group: company
  title: ''
  type: Jobs
  url: https://jobs.propertymark.co.uk/
- group: auth
  title: security.txt pointing at the Pixl8 vulnerability disclosure policy (Pixl8 builds the Preside CMS site)
  type: SecurityTxt
  url: https://www.propertymark.co.uk/.well-known/security.txt
- group: auth
  title: Vulnerability disclosure policy referenced by Propertymark's security.txt
  type: VulnerabilityDisclosure
  url: https://pixl8.com/en/vulnerability-disclosure-policy.html
- group: other
  title: 261 URLs, HTTP 200
  type: Sitemap
  url: https://www.propertymark.co.uk/sitemap.xml
- group: other
  title: ''
  type: Robots
  url: https://www.propertymark.co.uk/robots.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.propertymark.co.uk/privacy-policy.html
- group: other
  title: Cookie policy. Propertymark publishes no website terms-of-service page - /terms.html, /terms-and-conditions.html, /terms-of-use.html and /terms-conditions.html all return HTTP 404
  type: CookiePolicy
  url: https://www.propertymark.co.uk/cookie-policy.html
- group: operate
  title: Contact Propertymark; the site's obfuscated footer address is help@propertymark.co.uk
  type: Contact
  url: https://www.propertymark.co.uk/contact.html
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCwPUqKRQZ7ezBwbc0yrOjxQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/propertymark/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/PropertymarkUK/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/propertymarkuk
- group: other
  href: https://artifacts.apis.io/propertymark/privacy/propertymark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/propertymark-privacy-policy.yml
created: '2026-07-26'
description: 'Propertymark is the United Kingdom''s largest professional body for property agents, formed in 2017 from the merger of the National Association of Estate Agents (NAEA), the Association of Residential Letting Agents (ARLA), the Institute of Commercial and Business Agents (ICBA) and the National Association of Valuers and Auctioneers (NAVA), and representing "over 19,000 members" across residential sales, lettings, commercial property, inventories, auctions and valuation. Its home market is the United Kingdom - England, Scotland, Wales, Northern Ireland and the Channel Islands. In the property value chain it sits on the agent-accreditation and consumer-protection side, not the listings side: it publishes the Conduct and Membership Rules, operates a government-approved Client Money Protection scheme, runs Propertymark Qualifications as the sector''s specialist awarding organisation, and lobbies government on estate and letting agency regulation. Its API posture is the flat, honest
  zero. There is no developer portal, no documented API, no SDK, no webhooks and no published machine-readable contract of any kind: developer.propertymark.co.uk, developers.propertymark.co.uk, api.propertymark.co.uk, data.propertymark.co.uk and standards.propertymark.co.uk all fail DNS resolution, and /openapi.json, /swagger.json, /api-docs, /api, /developers, /docs, /$metadata and /odata all return honest HTTP 404s from www.propertymark.co.uk. RESO is entirely absent - the site''s own search returns "result: 0 of 0" for both "RESO" and "OData" - because the United Kingdom has no MLS and therefore no listing-data certification layer to be certified against; UK residential listings reach consumers through the Rightmove/Zoopla portal duopoly via agency CRM software, several of whose vendors (Reapit, Street, MRI Software, Dezrez, AgentOS, Coadjute, and Rightmove itself) appear in Propertymark''s own Industry Supplier directory. What Propertymark does publish freely is its rulebook: the Propertymark
  Conduct and Membership Rules PDF downloads anonymously with no login and no EULA. Its only machine-readable surface is undocumented - an internal Preside CMS JSON endpoint behind the public Find an Expert member directory - and its member area is SAML-gated, returning HTTP 401. Genuinely open UK property data comes from HM Land Registry and Ordnance Survey, not from the agents'' professional body.'
image: https://www.propertymark.co.uk/static/088fd899-9b36-4cd5-b685175e6c489b92/222x87_highestperformance__4a7c7e45a350/Propertymark-Company-logo.png
layout: provider
modified: '2026-07-26'
name: Propertymark
nav: Providers
network: true
overview: 'Propertymark is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, United Kingdom, Industry Body, Estate Agents, and Rentals.


  Propertymark''s developer surface includes signup flow, developer portal, engineering blog, support, YouTube channel, and 35 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 17.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 19.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/propertymark/propertymark-2026-09-02T152200.png
security:
- kind: domain-security
  name: Propertymark Domain Security
  slug: propertymark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Propertymark Vulnerability Disclosure
  slug: propertymark-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: propertymark
tags:
- Real Estate
- United Kingdom
- Industry Body
- Estate Agents
- Rentals
- Property Management
- Standards
- Certification
- Client Money Protection
- Commercial Real Estate
- Valuation
- PropTech
website: https://www.propertymark.co.uk/
---
