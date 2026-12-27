---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''http://www.exacttarget.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.salesforce.com/marketing/engagement/?d=www.exacttarget.com%2F&internal=true&bc=DB — a different registrable domain (exacttarget.com -> salesforce.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/exact-target/vendors/exact-target-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exact-target-vendors.yml
- group: agent
  href: https://artifacts.apis.io/exact-target/llms/exact-target-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exact-target-llms.txt
- group: agent
  href: https://artifacts.apis.io/exact-target/well-known/exact-target-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exact-target-well-known.yml
- group: other
  href: https://artifacts.apis.io/exact-target/hosts/exact-target-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exact-target-hosts.yml
- group: build
  href: https://artifacts.apis.io/exact-target/integrations/exact-target-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/exact-target-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/exact-target/packages/exact-target-packages.yml
  title: ''
  type: SDKs
  url: packages/exact-target-packages.yml
- group: build
  href: https://artifacts.apis.io/exact-target/packages/exact-target-packages.yml
  title: ''
  type: Packages
  url: packages/exact-target-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.salesforce.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesforce.com/company/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesforce.com/slack/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.salesforce.com/news/
- group: start
  title: ''
  type: Login
  url: https://iis.digital.salesforce.com/services/auth/login
- group: other
  title: ''
  type: Leadership
  url: https://www.salesforce.com/company/leadership/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.salesforce.com/
- group: company
  title: ''
  type: Blog
  url: https://admin.salesforce.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.salesforce.com/blog/onboard-employees-customer-journey/
- group: docs
  title: ''
  type: Documentation
  url: https://help.salesforce.com/
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: auth
  href: https://artifacts.apis.io/exact-target/security/exact-target-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exact-target-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.exacttarget.com/
coverage:
  checked: '2026-11-25'
  detail: ExactTarget was absorbed into Salesforce Marketing Cloud in 2013; www.exacttarget.com 301-redirects to Salesforce's email-marketing product page and the Fuel APIs live on under the salesforce-marketing-cloud successor profile.
  evidence:
  - status: 401
    url: https://help.salesforce.com/mcp/v1
  - status: 200
    url: http://www.exacttarget.com/
  - status: 301
    url: http://www.exacttarget.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: ExactTarget was a digital marketing and email-marketing automation SaaS company founded in 2000 in Indianapolis, Indiana. It built the Fuel developer platform and Interactive Marketing Hub for email, mobile, and social campaign automation, went public on the NYSE (ticker ET) in March 2012, and was acquired by Salesforce in December 2013 for approximately 2.5 billion dollars. ExactTarget became the foundation of Salesforce Marketing Cloud; the exacttarget.com domain now redirects to the Salesforce Marketing Cloud email-marketing product and the former developer.exacttarget.com Fuel/Code@ API platform (REST and SOAP APIs) has been retired and folded into the Salesforce Marketing Cloud developer surface. This profile is retained in the API Evangelist network as a historical/acquired-company record.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/exact-target.png
layout: provider
modified: '2026-08-21'
name: Exact Target
nav: Providers
network: true
overview: 'Exact Target is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email Marketing, Marketing Automation, Digital Marketing, and Software-as-a-Service.


  Exact Target''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 20.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.07
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exact-target/exact-target-2026-07-25T213835.png
security:
- kind: domain-security
  name: Exact Target Domain Security
  slug: exact-target-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exact-target
tags:
- Company
- Email Marketing
- Marketing Automation
- Digital Marketing
- Software-as-a-Service
- Acquired
- Salesforce Marketing Cloud
website: http://www.exacttarget.com/
---
