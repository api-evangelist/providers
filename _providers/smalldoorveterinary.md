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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/smalldoorveterinary/plans/smalldoorveterinary-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smalldoorveterinary-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/smalldoorveterinary/hosts/smalldoorveterinary-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/smalldoorveterinary-hosts.yml
- group: other
  href: https://artifacts.apis.io/smalldoorveterinary/vendors/smalldoorveterinary-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/smalldoorveterinary-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/smalldoorvet
- group: company
  title: ''
  type: Website
  url: https://www.smalldoorvet.com/
- group: auth
  href: https://artifacts.apis.io/smalldoorveterinary/security/smalldoorveterinary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smalldoorveterinary-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.smalldoorvet.com/about-us/
- group: other
  title: ''
  type: Leadership
  url: https://www.smalldoorvet.com/team/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.smalldoorvet.com/membership/
- group: company
  title: ''
  type: Blog
  url: https://www.smalldoorvet.com/learning-center/
- group: company
  title: ''
  type: Careers
  url: https://www.smalldoorvet.com/careers/
- group: start
  title: ''
  type: SignUp
  url: https://onboarding.smalldoorvet.com/signup/plan-selection
- group: start
  title: ''
  type: Login
  url: https://app.smalldoorvet.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smalldoorvet.com/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smalldoorvet.com/legal/privacy/
- group: other
  title: ''
  type: Accessibility
  url: https://www.smalldoorvet.com/accessibility/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/smalldoor
coverage:
  checked: '2026-12-24'
  detail: Small Door Veterinary is a consumer veterinary clinic membership business; www.smalldoorvet.com and its sitemap link no developer portal, API docs or spec, its GitHub org smalldoorvet lists no public repos, and api.smalldoorvet.com (observed host, not advertised) answers 403 at its root.
  evidence:
  - status: 200
    url: https://www.smalldoorvet.com/
  - status: 200
    url: https://www.smalldoorvet.com/sitemap.xml
  - status: 403
    url: https://api.smalldoorvet.com/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Small Door Veterinary is a membership-based veterinary care company operating clinics in New York City, Boston and the Washington, DC area. Its membership includes an annual exam, 24/7 telemedicine and same- or next-day appointments, with pay-as-you-go also offered; services span wellness exams, vaccinations, dentistry, urgent care, diagnostics, pharmacy and surgery, booked through its web and mobile apps. The company has announced it is joining forces with Bond Vet. No public developer API is advertised on its site.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/8UENbXxJBLSPqAMXg3QaqndyRri2/social-images/social-1779205584005-og-default.webp
layout: provider
modified: '2026-12-24'
name: Small Door Veterinary
nav: Providers
network: true
overview: 'Small Door Veterinary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, Pet Care, Healthcare, and Telehealth.


  Small Door Veterinary''s developer surface includes pricing, engineering blog, signup flow, and 14 more developer resources.'
plans:
- name: Small Door Veterinary Plans Pricing
  plan_count: 2
  slug: smalldoorveterinary-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Small Door Veterinary Rate Limits
  slug: smalldoorveterinary-rate-limits
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Small Door Veterinary Domain Security
  slug: smalldoorveterinary-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: smalldoorveterinary
tags:
- Company
- Veterinary
- Pet Care
- Healthcare
- Telehealth
- Membership
- Consumer Services
website: https://www.smalldoorvet.com/
---
