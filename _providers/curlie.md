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
  href: https://artifacts.apis.io/curlie/hosts/curlie-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/curlie-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.curlie.org/docs/en/privacypolicy.html
- group: docs
  title: ''
  type: Documentation
  url: https://www.curlie.org/docs/en/rdf.html
- group: auth
  href: https://artifacts.apis.io/curlie/security/curlie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curlie-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/curlie-directory
- group: company
  title: ''
  type: Website
  url: https://www.curlie.org
- group: company
  title: ''
  type: About
  url: https://www.curlie.org/docs/en/about.html
- group: operate
  title: ''
  type: Help
  url: https://www.curlie.org/docs/en/help/helpmain.html
- group: other
  title: ''
  type: Become an Editor
  url: https://www.curlie.org/docs/en/add.html
- group: operate
  title: ''
  type: Forums
  url: https://www.resource-zone.com/forum/
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Curlie
coverage:
  checked: '2026-12-22'
  detail: The provider's documentation pages are static HTML without a published OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.curlie.org/docs/en/rdf.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-27'
description: Curlie is a multilingual, human-edited web directory and the official successor to the Open Directory Project (ODP), also known as DMOZ. After the DMOZ directory was shut down in March 2017, the editor community relaunched the project as Curlie to continue cataloging websites by topic across more than 90 languages. Curlie is maintained entirely by volunteer editors who review and categorize submitted sites into a hierarchical taxonomy used as a reference by search engines and researchers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/curlie.png
layout: provider
modified: '2026-04-28'
name: Curlie
nav: Providers
network: true
overview: 'Curlie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Categorization, Directory, DMOZ, Editorial, and Human-Edited.


  Curlie''s developer surface includes documentation and 10 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 9.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.61
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curlie/curlie-2026-06-20T175335.png
security:
- kind: domain-security
  name: Curlie Domain Security
  slug: curlie-domain-security
  summary_line: TLSv1.2
slug: curlie
tags:
- Categorization
- Directory
- DMOZ
- Editorial
- Human-Edited
- Open Directory
- Search
- Taxonomy
- Web Directory
website: https://www.curlie.org
---
