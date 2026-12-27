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
- group: agent
  href: https://artifacts.apis.io/talknagish-com/llms/talknagish-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/talknagish-com-llms.txt
- group: other
  href: https://artifacts.apis.io/talknagish-com/hosts/talknagish-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/talknagish-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/talknagish-com/vendors/talknagish-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/talknagish-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.talknagish.com/
- group: auth
  href: https://artifacts.apis.io/talknagish-com/security/talknagish-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/talknagish-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://talknagish.com/
- group: company
  title: ''
  type: Blog
  url: https://rylo.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.rylo.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rylo.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rylo.com/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sign
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://rylo.com/legal/accessibility
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rylo.com/legal/privacy
coverage:
  checked: '2026-12-24'
  detail: Nagish (now Rylo, rylo.com) is a consumer captioning app whose site, llms.txt, sitemap and help center (docs.talknagish.com redirects to help.rylo.com end-user articles) publish no API, developer portal or machine-readable contract.
  evidence:
  - status: 200
    url: https://talknagish.com/
  - status: 200
    url: https://rylo.com/llms.txt
  - status: 200
    url: https://docs.talknagish.com/
  - status: 404
    url: https://rylo.com/pricing
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Rylo (Nagish Inc. dba Rylo, formerly Nagish, renamed in June 2026) builds communication and captioning tools for people who are Deaf, hard of hearing or speech-disabled: an FCC-certified app that captions phone calls in real time on iOS and Android using the user''s existing number, live transcription of in-person conversations, Rylo Desktop captions for video meetings, and AI sign-language translation (Rylo Sign, from its acquisition of sign.mt). It is a consumer service with no public developer program or API.'
image: https://rylo.com/_astro/og-home.C_dwQlxP_Z2wCxnF.jpeg?dpl=dpl_DtFM2sQopLQ4gKZtFNTYnAWuN8xE
layout: provider
modified: '2026-12-24'
name: Rylo
nav: Providers
network: true
overview: 'Rylo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Accessibility, Call Captioning, Live Transcription, Deaf Services, and Hearing Loss.


  Rylo''s developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
plans:
- name: Rylo Plans Pricing
  plan_count: 0
  slug: talknagish-com-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rylo Domain Security
  slug: talknagish-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: talknagish-com
tags:
- Accessibility
- Call Captioning
- Live Transcription
- Deaf Services
- Hearing Loss
- Mobile App
website: https://talknagish.com/
---
