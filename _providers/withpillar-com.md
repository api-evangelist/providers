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
  href: https://artifacts.apis.io/withpillar-com/hosts/withpillar-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/withpillar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/withpillar-com/vendors/withpillar-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/withpillar-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/withpillar-com/packages/withpillar-com-packages.yml
  title: ''
  type: SDKs
  url: packages/withpillar-com-packages.yml
- group: build
  href: https://artifacts.apis.io/withpillar-com/packages/withpillar-com-packages.yml
  title: ''
  type: Packages
  url: packages/withpillar-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/withpillar-com/security/withpillar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withpillar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withpillar.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withpillar
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withpillar/
coverage:
  checked: '2026-12-24'
  detail: Y Combinator lists Pillar (S21) as Acquired, withpillar.com serves a Squarespace 'Website Expired' page, the SDK's documented tenant host platform.withpillar.com no longer resolves, and the @pillar/sdk package its README names was never on npm.
  evidence:
  - status: 404
    url: https://withpillar.com
  - status: 0
    url: https://platform.withpillar.com/
  - status: 200
    url: https://www.ycombinator.com/companies/pillar
  - status: 200
    url: https://github.com/withpillar
  reason: defunct
  state: none
created: '2026-12-24'
description: Pillar (With Pillar Inc.) was a New York health-coaching technology company from Y Combinator's Summer 2021 batch that built software to integrate health education and behavior-change coaching into everyday care, partnering with healthcare organizations on digital coaching and clinical programs, and shipped a TypeScript SDK for embedding its coaching widgets. Y Combinator now lists the company as acquired; withpillar.com serves a Squarespace 'Website Expired' page and its platform host no longer resolves.
image: https://bookface-images.s3.amazonaws.com/small_logos/30c7708edb83cf00c907f0e9d282b18823eb25e1.png
layout: provider
modified: '2026-12-24'
name: Pillar
nav: Providers
network: true
overview: Pillar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Healthcare, Health Coaching, and Consumer Health Services.
random_paper: 12
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pillar Domain Security
  slug: withpillar-com-domain-security
  summary_line: TLSv1.3
slug: withpillar-com
tags:
- Company
- Digital Health
- Healthcare
- Health Coaching
- Consumer Health Services
- Defunct
website: https://withpillar.com
---
