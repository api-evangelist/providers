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
    rate_limit_signal: documented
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
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/amedes-group/hosts/amedes-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amedes-group-hosts.yml
- group: build
  href: https://artifacts.apis.io/amedes-group/integrations/amedes-group-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amedes-group-integration-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.amedes-group.com/unternehmen/newsroom/anmeldung-kundenmagazin.html
- group: auth
  href: https://artifacts.apis.io/amedes-group/security/amedes-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amedes-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amedes-group.com/
- group: company
  title: ''
  type: Blog
  url: https://newsroom.amedes-group.com/
- group: operate
  title: ''
  type: Support
  url: https://www.amedes-group.com/unternehmen/kontakt.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amedes-group.com/agb.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amedes-group.com/footer/datenschutz.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amedes-gruppe
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/amedesgroup
created: '2026-12-09'
description: The amedes Group (amedes-Gruppe, parent entity amedes Holding GmbH) is a German provider of interdisciplinary medical diagnostic services for patients, office-based physicians and hospitals at locations in Germany, Belgium, Austria and Dubai. It covers laboratory medicine, microbiology, pathology, cytology, human genetics, prenatal and reproductive medicine, gynaecological and internal endocrinology, haemostaseology, oncology and rheumatology, and manages hospital laboratories. Physicians order tests through its ixserv order-entry web portal and laboratory portal, which take patient data over an interface from practice software. No public developer API or API documentation was found on its website.
image: https://www.amedes-group.com/_assets/d520de923ac5980f7c00dcf4542702c2/img/logos/logo_amedes.svg
layout: provider
modified: '2026-12-09'
name: Amedes Group
nav: Providers
network: true
overview: 'Amedes Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Diagnostics, Laboratory Medicine, and Human Genetics.


  Amedes Group''s developer surface includes engineering blog, support, YouTube channel, and 8 more developer resources.'
plans:
- name: Amedes Group Plans Pricing
  plan_count: 0
  slug: amedes-group-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Amedes Group Rate Limits
  slug: amedes-group-rate-limits
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 12.1
      score: 7.1
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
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
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Amedes Group Domain Security
  slug: amedes-group-domain-security
  summary_line: TLSv1.2 · DMARC
slug: amedes-group
tags:
- Company
- Healthcare
- Medical Diagnostics
- Laboratory Medicine
- Human Genetics
- Pathology
- Germany
website: https://www.amedes-group.com/
---
