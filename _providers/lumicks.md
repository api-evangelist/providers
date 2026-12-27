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
- group: auth
  href: https://artifacts.apis.io/lumicks/security/lumicks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumicks-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lumicks.com/news
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/lumicks/pylake/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/lumicks/pylake/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/lumicks/pylake/blob/main/contributing.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/lumicks/pylake/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://lumicks.com/
- group: company
  title: ''
  type: About
  url: https://lumicks.com/about/
- group: docs
  title: ''
  type: Documentation
  url: https://lumicks-pylake.readthedocs.io/en/stable/
- group: docs
  title: ''
  type: APIReference
  url: https://lumicks-pylake.readthedocs.io/en/stable/api.html
- group: start
  title: ''
  type: GettingStarted
  url: https://lumicks-pylake.readthedocs.io/en/stable/install.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lumicks
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/lumicks/pylake
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumicks.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://lumicks.com/contact/
- group: build
  href: https://artifacts.apis.io/lumicks/packages/lumicks-packages.yml
  title: ''
  type: SDKs
  url: packages/lumicks-packages.yml
- group: build
  href: https://artifacts.apis.io/lumicks/packages/lumicks-packages.yml
  title: ''
  type: Packages
  url: packages/lumicks-packages.yml
- group: operate
  href: https://artifacts.apis.io/lumicks/changelog/lumicks-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lumicks-changelog.yml
- group: agent
  href: https://artifacts.apis.io/lumicks/llms/lumicks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumicks-llms.txt
- group: agent
  href: https://artifacts.apis.io/lumicks/well-known/lumicks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumicks-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumicks/privacy/lumicks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lumicks-privacy-policy.yml
created: '2026-07-17'
description: 'LUMICKS is a life-science instrumentation company that builds tools to directly measure molecular and cellular interactions. Its Dynamic Single-Molecule platform, the C-Trap, uses optical tweezers to resolve real-time biomolecular interactions at the single-molecule level, while its Cell Avidity platforms (Avidion and the compact z-Movi) quantify the binding strength between immune cells and their targets for immuno-oncology, CAR-T, and antibody-therapeutics research. The developer surface is client-side: the official Apache-2.0 Python library lumicks.pylake analyzes single-molecule optical-tweezer data exported from the Bluelake acquisition software (force calibration, force-distance curve fitting, kymo/scan imaging, kymotracking, population dynamics), and bluelake-scripting automates instrument control. LUMICKS publishes no hosted public web API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lumicks.png
layout: provider
modified: '2026-10-06'
name: LUMICKS
nav: Providers
network: true
overview: 'LUMICKS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Life Sciences, Biotechnology, and Scientific Instruments.


  LUMICKS''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, changelog, and 15 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    - against: base
      contribution: 3.11
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 18.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.1
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 55.4
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 50.0
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lumicks/lumicks-2026-07-25T225709.png
security:
- kind: domain-security
  name: LUMICKS Domain Security
  slug: lumicks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lumicks
tags:
- Company
- Health Tech
- Life Sciences
- Biotechnology
- Scientific Instruments
- Single Molecule
- Optical Tweezers
- Immuno-Oncology
- Data Analysis
- Python SDK
website: https://lumicks.com/
---
