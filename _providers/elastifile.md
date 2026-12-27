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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/elastifile/llms/elastifile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elastifile-llms.txt
- group: agent
  href: https://artifacts.apis.io/elastifile/well-known/elastifile-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elastifile-well-known.yml
- group: other
  href: https://artifacts.apis.io/elastifile/hosts/elastifile-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elastifile-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.cloud.google.com/filestore/pricing
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S-469134422:1794458175696981
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googlecloudPlatform/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloud.google.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cloud.google.com/filestore/docs/reference/rest
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.home.google.com/matter/checklist
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: auth
  href: https://artifacts.apis.io/elastifile/security/elastifile-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/elastifile-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/elastifile/security/elastifile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elastifile-domain-security.yml
- group: company
  title: Google Cloud Filestore (successor product)
  type: Website
  url: https://cloud.google.com/filestore
coverage:
  checked: '2026-11-11'
  detail: Elastifile was acquired by Google in 2019 and www.elastifile.com 301-redirects to Google Cloud Filestore; no independent API, docs or SDK surface remains.
  evidence:
  - status: 301
    url: https://www.elastifile.com/
  - status: 301
    url: https://elastifile.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Elastifile was an enterprise cloud file-storage company founded in 2013 in Tel Aviv, Israel. It built a software-defined, scale-out distributed file system (the Elastifile Cloud File System / ECFS) that delivered elastic, high-performance NFS-compatible shared storage for enterprise-grade applications running at scale in the public cloud, with the ability to scale capacity out or in on demand. Backed by Battery Ventures and Lightspeed Venture Partners (among others), Elastifile was acquired by Google Cloud in August 2019 (reported at roughly $200M) and its technology was folded into Google Cloud Filestore, powering the Filestore High Scale / Enterprise tiers. Elastifile no longer operates as an independent company or brand: elastifile.com redirects to Google Cloud Filestore, and there is no standalone Elastifile developer portal, API, or SDK surface to enrich.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elastifile.png
layout: provider
modified: '2026-11-11'
name: Elastifile
nav: Providers
network: true
overview: 'Elastifile is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Cloud Storage, File Storage, and Enterprise.


  Elastifile''s developer surface includes sandbox, pricing, changelog, engineering blog, API reference, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 24.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 42.9
  previous_composite: 25.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elastifile/elastifile-2026-07-25T213053.png
security:
- kind: domain-security
  name: Elastifile Domain Security
  slug: elastifile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Elastifile Vulnerability Disclosure
  slug: elastifile-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: elastifile
tags:
- Company
- Storage
- Cloud Storage
- File Storage
- Enterprise
- Infrastructure
- Acquired
- Google Cloud
website: https://cloud.google.com/filestore
---
