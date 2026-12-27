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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/aira-alternative-energy-equipment/well-known/aira-alternative-energy-equipment-airahome-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aira-alternative-energy-equipment-airahome-security.txt
- group: auth
  href: https://artifacts.apis.io/aira-alternative-energy-equipment/security/aira-alternative-energy-equipment-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aira-alternative-energy-equipment-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/aira-alternative-energy-equipment/llms/aira-alternative-energy-equipment-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aira-alternative-energy-equipment-llms.txt
- group: auth
  href: https://artifacts.apis.io/aira-alternative-energy-equipment/well-known/aira-alternative-energy-equipment-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aira-alternative-energy-equipment-www-security.txt
- group: auth
  href: https://artifacts.apis.io/aira-alternative-energy-equipment/well-known/aira-alternative-energy-equipment-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aira-alternative-energy-equipment-security.txt
- group: auth
  href: https://artifacts.apis.io/aira-alternative-energy-equipment/well-known/aira-alternative-energy-equipment-company-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aira-alternative-energy-equipment-company-security.txt
- group: agent
  href: https://artifacts.apis.io/aira-alternative-energy-equipment/well-known/aira-alternative-energy-equipment-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aira-alternative-energy-equipment-well-known.yml
- group: other
  href: https://artifacts.apis.io/aira-alternative-energy-equipment/hosts/aira-alternative-energy-equipment-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aira-alternative-energy-equipment-hosts.yml
- group: other
  href: https://artifacts.apis.io/aira-alternative-energy-equipment/vendors/aira-alternative-energy-equipment-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aira-alternative-energy-equipment-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airahome.com/de-de/legal/nutzungsbedingungen-app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airahome.com/de-de/legal/datenschutz
- group: company
  title: ''
  type: Newsroom
  url: https://www.airahome.com/de-de/news
- group: company
  title: ''
  type: Blog
  url: https://www.airahome.com/de-de/blog
- group: auth
  href: https://artifacts.apis.io/aira-alternative-energy-equipment/security/aira-alternative-energy-equipment-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aira-alternative-energy-equipment-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aira-alternative-energy-equipment/security/aira-alternative-energy-equipment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aira-alternative-energy-equipment-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airahome.com
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any probed host.
  evidence:
  - status: 0
    url: https://api.airahome.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Aira is a clean‑energy company delivering air‑source heat pump solutions for residential homes. Their mission is to lead the clean energy revolution by providing efficient, sustainable heating and cooling systems that reduce carbon emissions and lower energy costs for homeowners. Through innovative technology and a focus on renewable energy, Aira helps households transition to greener energy sources while improving comfort and performance.
image: https://www.airahome.com/_next/image?url=https://cms-assets.prod.airahome.com/medium_Aira_logo_yellow_395ef9b1f0.jpg&w=1080&q=75
layout: provider
modified: '2026-12-06'
name: Aira
nav: Providers
network: true
overview: 'Aira is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Clean Energy, Heat Pump, Renewables, and Home Heating.


  Aira''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.65
      facet: regulatory
      mean: 13.2
      score: 17.5
      weight: 0.15
    base: 11.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.53
  coverage:
    artifact_dirs: 10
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
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 12.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aira-alternative-energy-equipment/aira-alternative-energy-equipment-2026-12-08T092332.png
security:
- kind: domain-security
  name: Aira Domain Security
  slug: aira-alternative-energy-equipment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aira Vulnerability Disclosure
  slug: aira-alternative-energy-equipment-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: aira-alternative-energy-equipment
tags:
- Company
- Clean Energy
- Heat Pump
- Renewables
- Home Heating
website: https://airahome.com
---
