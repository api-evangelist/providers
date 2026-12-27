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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/sovatohealth/hosts/sovatohealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sovatohealth-hosts.yml
- group: build
  href: https://artifacts.apis.io/sovatohealth/integrations/sovatohealth-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sovatohealth-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/sovatohealth/security/sovatohealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sovatohealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sovato.com
- group: company
  title: ''
  type: Blog
  url: https://sovato.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://sovato.com/resources/newsroom
- group: company
  title: ''
  type: About
  url: https://sovato.com/company/about-us
- group: operate
  title: ''
  type: Contact
  url: https://sovato.com/contact-us
- group: company
  title: ''
  type: Careers
  url: https://sovato.com/company/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sovato
created: '2026-12-22'
description: Sovato (legal entity Sovato Health, Inc.) builds a remote robotic surgery and procedure platform that empowers healthcare organizations to implement and scale remote robotic surgery and procedure programs. Its platform connects the people, robotic systems, digital tools and clinical data of a remote surgical program, serving healthcare systems and robotic system manufacturers, and the company is ISO 13485:2016 certified. No public developer API or documentation is published on its site.
image: https://framerusercontent.com/assets/SeZoaVLGduBcQFkMAcYWgOR4.png
layout: provider
modified: '2026-12-24'
name: Sovato
nav: Providers
network: true
overview: 'Sovato is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Robotic Surgery, and Telesurgery.


  Sovato''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.05
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sovato Domain Security
  slug: sovatohealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sovatohealth
tags:
- Company
- Healthcare
- Medical Devices
- Robotic Surgery
- Telesurgery
- Remote Surgery
- Health Tech
website: https://sovato.com
---
