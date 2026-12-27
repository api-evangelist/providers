---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 2
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.ossovr.com/
- group: agent
  href: https://artifacts.apis.io/ossovr/llms/ossovr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ossovr-llms.txt
- group: other
  href: https://artifacts.apis.io/ossovr/hosts/ossovr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ossovr-hosts.yml
- group: build
  href: https://artifacts.apis.io/ossovr/integrations/ossovr-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ossovr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ossovr/vendors/ossovr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ossovr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ossovr/security/ossovr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ossovr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ossovr.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ossovr.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.ossovr.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://www.ossovr.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ossovr.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ossovr.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://www.ossovr.com/contact
- group: company
  title: ''
  type: About
  url: https://www.ossovr.com/about
- group: start
  title: ''
  type: Login
  url: https://app.ossovr.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/osso-vr
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ossovr.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: 'Osso VR publishes no developer docs or API contract: dev.ossovr.com and app.ossovr.com are login-only web-app shells, go.ossovr.com/mcp answers 403, and www.ossovr.com (llms.txt included) covers only product, research and press pages.'
  evidence:
  - status: 200
    url: https://www.ossovr.com/
  - status: 200
    url: https://dev.ossovr.com/
  - status: 403
    url: https://go.ossovr.com/mcp
  - status: 200
    url: https://www.ossovr.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Osso VR is an immersive virtual-reality procedural-skills training platform for healthcare, co-founded in 2016 by orthopedic surgeon Justin Barad, MD. It serves health systems and nurse educators (onboarding and procedural confidence), medical-device and life-science companies (Osso Enterprise, with integrated performance analytics), and medical education (Osso Academy learning paths with objective assessment). Its web app and customer portals sit behind a login and the company publishes no public developer API; it is backed by SignalFire.
image: https://cdn.prod.website-files.com/60c079a900a87db2d13e7134/60fa42bfc62bd10970715ef4_Osso-Webclip.png
layout: provider
modified: '2026-12-23'
name: Osso VR
nav: Providers
network: true
overview: 'Osso VR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Virtual Reality, Medical Education, and Surgical Training.


  Osso VR''s developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
plans:
- name: Osso VR Plans Pricing
  plan_count: 0
  slug: ossovr-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 14.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Osso VR Domain Security
  slug: ossovr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ossovr
tags:
- Company
- Healthcare
- Virtual Reality
- Medical Education
- Surgical Training
- Simulation
website: https://www.ossovr.com/
---
