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
- group: other
  href: https://artifacts.apis.io/phrase-health/hosts/phrase-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/phrase-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/phrase-health/vendors/phrase-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/phrase-health-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.phrasehealth.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.phrasehealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.phrasehealth.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.phrasehealth.com/resources-categories/news
- group: company
  title: ''
  type: Blog
  url: https://www.phrasehealth.com/resources-categories/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phrasehealth
- group: auth
  href: https://artifacts.apis.io/phrase-health/security/phrase-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phrase-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.phrasehealth.com/
coverage:
  checked: '2026-12-18'
  detail: The site provides no developer portal or public API documentation.
  evidence:
  - status: 200
    url: https://www.phrasehealth.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Phrase Health provides a data platform that transforms complex healthcare data into actionable insights for health systems. Their solutions include content management, knowledge synchronization, order variation reduction, and investigator tools, helping organizations improve clinical informatics, quality, operations, and analytics. The platform integrates with existing EHR systems, offering dashboards, reporting, and decision support to enhance patient care and operational efficiency.
image: https://cdn.prod.website-files.com/681b733a4fb63a9cf4a1eae4/681c8a2413fc7dd4aa7fe18a_SOCIAL%20PREVIEW%20(2).jpg
layout: provider
modified: '2026-12-18'
name: Phrase Health
nav: Providers
network: true
overview: 'Phrase Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Data Platform, Analytics, and Clinical Informatics.


  Phrase Health''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 11.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.82
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Phrase Health Domain Security
  slug: phrase-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: phrase-health
tags:
- Company
- Healthcare
- Data Platform
- Analytics
- Clinical Informatics
website: https://www.phrasehealth.com/
---
