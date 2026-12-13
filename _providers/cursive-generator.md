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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/cursive-generator/conformance/cursive-generator-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cursive-generator-conformance.yml
- group: other
  href: https://artifacts.apis.io/cursive-generator/hosts/cursive-generator-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cursive-generator-hosts.yml
- group: other
  href: https://artifacts.apis.io/cursive-generator/vendors/cursive-generator-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cursive-generator-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cursive-generator.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cursive-generator.app/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://cursive-generator.app/blog
- group: auth
  href: https://artifacts.apis.io/cursive-generator/security/cursive-generator-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cursive-generator-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cursive-generator.app
- group: docs
  title: ''
  type: Documentation
  url: https://cursive-generator.app/about
- group: commercial
  title: ''
  type: Pricing
  url: https://cursive-generator.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://cursive-generator.app/contact
coverage:
  checked: '2026-12-05'
  detail: The site provides only a web UI for generating cursive text and does not expose any API endpoints or developer documentation.
  evidence:
  - status: 200
    url: https://cursive-generator.app/
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: Cursive Generator is a free online tool that transforms any input text into cursive handwriting using 28 distinct font styles. It runs entirely in the browser, allowing users to customize size, color, and background, and export results as transparent PNGs or scalable SVGs. No data is uploaded to a server; all rendering happens client‑side, making it a privacy‑friendly solution for creating signatures, invitations, logos, tattoos, and social media graphics. The site also offers a blog with tips and examples, and provides clear privacy and terms pages.
image: https://cursive-generator.app/imgs/features/cursive-preview.webp
layout: provider
modified: '2026-11-08'
name: Cursive Generator
nav: Providers
network: true
overview: 'Cursive Generator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Text, Font, and Cursive.


  Cursive Generator''s developer surface includes engineering blog, documentation, pricing, support, and 7 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 15.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 6.4
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cursive Generator Domain Security
  slug: cursive-generator-domain-security
  summary_line: TLSv1.3
slug: cursive-generator
tags:
- Company
- Design
- Text
- Font
- Cursive
website: https://cursive-generator.app
---
