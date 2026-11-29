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
    consent_identity: false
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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/openei/integrations/openei-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/openei-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: http://www.energy.gov/vulnerability-disclosure-policy
- group: other
  href: https://artifacts.apis.io/openei/hosts/openei-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openei-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://auth.openei.org/register?redir=https://openei.org/wiki/Main+Page
- group: auth
  href: https://artifacts.apis.io/openei/security/openei-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openei-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openei/security/openei-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openei-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openei.org/
- group: docs
  title: ''
  type: Documentation
  url: https://openei.org/wiki/Main_Page
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openei.org/services/
- group: docs
  title: ''
  type: APIReference
  url: https://api.openei.org/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://openei.org/wiki/Get_Involved
- group: operate
  title: ''
  type: Support
  url: https://openei.org/wiki/Help:Contents
- group: company
  title: ''
  type: Blog
  url: https://openei.org/wiki/Category:Blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openei.org/wiki/Terms_of_Service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openei.org/wiki/Privacy_Policy
created: '2026-09-23'
description: OpenEI (Open Energy Information) is a collaborative platform that provides free, open access to energy data, models, and analysis tools. It aims to accelerate the transition to sustainable energy by sharing information, fostering community contributions, and supporting research and policy development. The site hosts a wiki, datasets, and APIs for developers to retrieve energy-related information.
layout: provider
modified: '2026-09-23'
name: OpenEI
nav: Providers
network: true
overview: 'OpenEI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Data, Open Source, Community, and Research.


  OpenEI''s developer surface includes signup flow, documentation, API reference, getting-started guide, support, engineering blog, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 13.2
      score: 16.4
      weight: 0.15
    base: 20.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 45.2
    discoverability: 44.6
    operational_transparency: 9.5
  previous_composite: 20.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openei/openei-2026-10-11T112054.png
security:
- kind: domain-security
  name: OpenEI Domain Security
  slug: openei-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenEI Vulnerability Disclosure
  slug: openei-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: openei
tags:
- Energy
- Data
- Open Source
- Community
- Research
website: https://openei.org/
---
