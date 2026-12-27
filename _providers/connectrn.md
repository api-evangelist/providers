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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/connectrn/security/connectrn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/connectrn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.connectrn.com/
- group: other
  title: ''
  type: Profile
  url: https://forgeglobal.com/connectrn_stock/
- group: company
  title: ''
  type: Blog
  url: https://www.connectrn.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.connectrn.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.connectrn.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.connectrn.com/main-services-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.connectrn.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/connectRN
- group: operate
  title: ''
  type: StatusPage
  url: https://status.connectrn.com/
- group: design
  href: https://artifacts.apis.io/connectrn/lifecycle/connectrn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/connectrn-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/connectrn/packages/connectrn-packages.yml
  title: ''
  type: Packages
  url: packages/connectrn-packages.yml
- group: agent
  href: https://artifacts.apis.io/connectrn/llms/connectrn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/connectrn-llms.txt
- group: commercial
  href: https://artifacts.apis.io/connectrn/terms/connectrn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/connectrn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/connectrn/privacy/connectrn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/connectrn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/connectrn/eligibility/connectrn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/connectrn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/connectrn/data-license/connectrn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/connectrn-data-license.yml
coverage:
  checked: '2026-08-09'
  detail: connectRN ships only end-user products — a clinician mobile app and a facility web app at app.connectrn.com — and its application backend api.connectrn.com answers a plain-text `NotFound` 404 on every anonymously probed path including `/`, `/v1`, `/openapi.json` and `/graphql`; there is no developer portal, no docs host (developer/developers/docs.connectrn.com do not resolve), and no spec anywhere on the site or in the connectRN GitHub organization.
  evidence:
  - status: 404
    url: https://api.connectrn.com/openapi.json
  - status: 404
    url: https://api.connectrn.com/
  - status: 404
    url: https://www.connectrn.com/llms.txt
  - status: 404
    url: https://api.connectrn.com/.well-known/agent-card.json
  - status: 200
    url: https://connectrn.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-08-09'
description: connectRN is a Waltham, Massachusetts based per-diem (PRN) healthcare staffing marketplace that connects nurses, CNAs and allied clinicians with open shifts at hospitals, home health and hospice agencies, and skilled nursing facilities across the United States. Clinicians browse and claim shifts through the connectRN mobile app with no minimum commitment, no required weekends or holidays, and same-day pay; facilities post shifts, auto-backfill open coverage and approve timesheets through a web platform at app.connectrn.com. In April 2026 connectRN merged with SnapCare, combining connectRN's PRN clinician community with SnapCare's Booker workforce technology platform. connectRN operates a public status page but publishes no public developer program, API documentation, or machine-readable API contract; its API host api.connectrn.com serves the first-party mobile and web applications only.
image: https://cdn.prod.website-files.com/689ccaaf2d508bcba0f8168a/689cccfba48ff91d2ddeacfc_LogoMark_Registered_Purple.png
layout: provider
modified: '2026-08-09'
name: ConnectRN
nav: Providers
network: true
overview: 'ConnectRN is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health IT, Staffing, and Nursing.


  ConnectRN''s developer surface includes engineering blog, signup flow, and 15 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 15.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/connectrn/connectrn-2026-09-02T145131.png
security:
- kind: domain-security
  name: ConnectRN Domain Security
  slug: connectrn-domain-security
  summary_line: TLSv1.3 · DMARC
slug: connectrn
tags:
- Company
- Healthcare
- Health IT
- Staffing
- Nursing
- Workforce Management
- Marketplace
- Mobile App
website: https://www.connectrn.com/
---
