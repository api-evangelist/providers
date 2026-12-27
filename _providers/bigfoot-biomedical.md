---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/bigfoot-biomedical/security/bigfoot-biomedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigfoot-biomedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bigfootbiomedical.com/
- group: company
  title: ''
  type: Blog
  url: https://www.bigfootbiomedical.com/blog.html
- group: operate
  title: ''
  type: Support
  url: https://www.bigfootbiomedical.com/contact.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bigfootbiomedical.com/help/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bigfootbiomedical.com/help/terms_of_use.html
- group: auth
  title: ''
  type: Security
  url: https://www.bigfootbiomedical.com/security.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BigfootBiomedical
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/bigfoot-biomedical_stock/
- group: auth
  href: https://artifacts.apis.io/bigfoot-biomedical/security/bigfoot-biomedical-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bigfoot-biomedical-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/bigfoot-biomedical/well-known/bigfoot-biomedical-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bigfoot-biomedical-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bigfoot-biomedical/authentication/bigfoot-biomedical-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bigfoot-biomedical-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bigfoot-biomedical/scopes/bigfoot-biomedical-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bigfoot-biomedical-scopes.yml
- group: design
  href: https://artifacts.apis.io/bigfoot-biomedical/conformance/bigfoot-biomedical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bigfoot-biomedical-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bigfoot-biomedical/llms/bigfoot-biomedical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bigfoot-biomedical-llms.txt
coverage:
  checked: '2026-08-07'
  detail: Bigfoot Biomedical was acquired by Abbott in September 2023 and no longer exists as an independent company; bigfootbiomedical.com now CNAMEs to Abbott's platform (www-bigfootbiomedical-com.abbottapps.net), is headed "Bigfoot is Now Abbott", carries a 2024 copyright, and its 161-URL sitemap contains no developer, API or documentation page of any kind — the only live machine-readable document on any Bigfoot host is Salesforce Experience Cloud's own OIDC discovery file behind the login-gated Clinic Hub HCP portal.
  evidence:
  - status: 200
    url: https://www.bigfootbiomedical.com/sitemap.xml
  - status: 404
    url: https://www.bigfootbiomedical.com/openapi.json
  - status: 404
    url: https://www.bigfootbiomedical.com/.well-known/agent-card.json
  - status: 301
    url: https://www.bigfootbiomedical.com/developers
  - status: 401
    url: https://clinichub.bigfootbiomedical.com/openapi.json
  reason: defunct
  state: none
created: '2026-08-07'
description: Bigfoot Biomedical was a Milpitas, California medical-device company building connected insulin-management technology for people with insulin-requiring diabetes. Its flagship product, the FDA-cleared Bigfoot Unity Diabetes Management System, paired reusable smart insulin pen caps with Abbott FreeStyle Libre 2 iCGM data and a clinician-set dosing program, displaying real-time glucose values, trends and recommended correction doses on the pen cap itself, alongside a patient mobile app and a Salesforce-hosted Bigfoot Clinic Hub portal for healthcare professionals. Abbott announced its acquisition of Bigfoot in September 2023 and closed it the same month; the company is now fully absorbed into Abbott and its website is an Abbott-hosted archive headed "Bigfoot is Now Abbott." Bigfoot never operated a public developer program, and no OpenAPI, AsyncAPI, GraphQL SDL, SDK, webhook catalog or developer portal has ever been published on its own surface.
image: https://www.bigfootbiomedical.com/content/dam/corp/bigfoot-biomedical/press-releases/bigfoot-logo.png
layout: provider
modified: '2026-08-07'
name: Bigfoot Biomedical
nav: Providers
network: true
overview: 'Bigfoot Biomedical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Medical Devices, and Diabetes.


  Bigfoot Biomedical''s developer surface includes engineering blog, support, authentication, and 12 more developer resources.'
random_paper: 24
scopes:
- name: Bigfoot Biomedical Scopes
  scope_count: 36
  slug: bigfoot-biomedical-scopes
  summary_line: 36 scopes · authorizationCode/implicit
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 12.1
      score: 26.4
      weight: 0.15
    base: 8.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.45
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.4
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bigfoot-biomedical/bigfoot-biomedical-2026-08-07T162422.png
security:
- kind: authentication
  name: Bigfoot Biomedical Authentication
  slug: bigfoot-biomedical-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Bigfoot Biomedical Domain Security
  slug: bigfoot-biomedical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bigfoot Biomedical Vulnerability Disclosure
  slug: bigfoot-biomedical-vulnerability-disclosure
  summary_line: contact published
slug: bigfoot-biomedical
tags:
- Company
- Health
- Digital Health
- Medical Devices
- Diabetes
- Insulin Management
- Continuous Glucose Monitoring
- Connected Devices
- Acquired
website: https://www.bigfootbiomedical.com/
---
