---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - '{''url'': ''https://www.newvoicemedia.com/en-us'', ''status'': 301, ''note'': ''declared website redirects to https://www.vonage.com/contact-centers/ — a different registrable domain (newvoicemedia.com -> vonage.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Subscribe to VCC event notifications delivered over HTTPS and signed with a Vonage-Signature header.
  name: Vonage Contact Center Webhooks API
  slug: vonage-contact-center-webhooks-api
artifact_total: 5
asyncapis:
- description: ''
  name: Newvoicemedia Webhooks
  slug: newvoicemedia-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.vonage.com/blog/
- group: other
  title: Vonage
  type: ParentCompany
  url: https://apis.io/providers/vonage/
- group: company
  title: ''
  type: Website
  url: https://www.newvoicemedia.com/en-us
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs-vcc.atlassian.net/wiki/spaces/VCCA
- group: docs
  title: ''
  type: Documentation
  url: https://docs-vcc.atlassian.net/wiki/spaces/VCCA/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs-vcc.atlassian.net/wiki/spaces/VCCA/pages/3599630337/Trying+out+Vonage+Contact+Center+APIs
- group: auth
  href: https://artifacts.apis.io/newvoicemedia/authentication/newvoicemedia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/newvoicemedia-authentication.yml
- group: auth
  href: https://artifacts.apis.io/newvoicemedia/scopes/newvoicemedia-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/newvoicemedia-scopes.yml
- group: design
  href: https://artifacts.apis.io/newvoicemedia/conventions/newvoicemedia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/newvoicemedia-conventions.yml
- group: design
  href: https://artifacts.apis.io/newvoicemedia/asyncapi/newvoicemedia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/newvoicemedia-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/newvoicemedia/security/newvoicemedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/newvoicemedia-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/newvoicemedia/llms/newvoicemedia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/newvoicemedia-llms.txt
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/vonage/vonage-contact-centre-apis
- group: operate
  title: ''
  type: Contact
  url: https://docs-vcc.atlassian.net/wiki/spaces/VCCA/pages/3568074802
created: '2026-07-17'
description: NewVoiceMedia is a cloud contact-center (CCaaS) platform founded in the UK and acquired by Vonage in 2018, now delivered as Vonage Contact Center (VCC). Its developer program, still published under the newvoicemedia.com domain and the VCC documentation, exposes a suite of REST APIs for managing customer interactions, agent presence and availability, conversation analytics, call and interaction content (recordings and transcripts), insights and reporting stats, PCI-compliant payments, media channels, user administration, and event webhooks. All APIs authenticate with OAuth 2.0 client-credentials, returning a short-lived Bearer token, and are served from regional API gateways at https://{region}.api.cc.vonage.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/newvoicemedia.png
layout: provider
modified: '2026-10-06'
name: NewVoiceMedia
nav: Providers
network: true
overview: 'NewVoiceMedia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Contact Center, CCaaS, and Communications.


  The NewVoiceMedia catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  NewVoiceMedia''s developer surface includes engineering blog, documentation, getting-started guide, authentication, and 10 more developer resources.'
random_paper: 16
scopes:
- name: NewVoiceMedia Scopes
  scope_count: 10
  slug: newvoicemedia-scopes
  summary_line: 10 scopes · clientCredentials
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 27.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 27.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/newvoicemedia/newvoicemedia-2026-08-07T185150.png
security:
- kind: authentication
  name: NewVoiceMedia Authentication
  slug: newvoicemedia-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: NewVoiceMedia Domain Security
  slug: newvoicemedia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: newvoicemedia
tags:
- Company
- Cloud
- Contact Center
- CCaaS
- Communications
- Customer Experience
- Telephony
- Analytics
website: https://www.newvoicemedia.com/en-us
---
