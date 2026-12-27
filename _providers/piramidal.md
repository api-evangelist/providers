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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/piramidal/security/piramidal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/piramidal-trust-center.yml
- group: other
  href: https://artifacts.apis.io/piramidal/hosts/piramidal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/piramidal-hosts.yml
- group: build
  href: https://artifacts.apis.io/piramidal/integrations/piramidal-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/piramidal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/piramidal/vendors/piramidal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/piramidal-vendors.yml
- group: auth
  href: https://artifacts.apis.io/piramidal/security/piramidal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piramidal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://piramidal.ai
- group: company
  title: ''
  type: Blog
  url: https://piramidal.ai/blog/
- group: operate
  title: ''
  type: Contact
  url: https://piramidal.ai/contact-us/
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/piramidalinc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/piramidal-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/piramidalai/
coverage:
  checked: '2026-12-23'
  detail: piramidal.ai is a five-page Next.js marketing site (home, blog, join-us, contact-us) for its Marcy EEG agent and Fabryc infrastructure with no docs, API reference or llms.txt; docs.piramidal.ai and api.piramidal.ai answer an empty 404, the piramidal-ai GitHub org has no public repos, and the only other surface is an Oneleet trust center.
  evidence:
  - status: 200
    url: https://piramidal.ai
  - status: 404
    url: https://docs.piramidal.ai
  - status: 404
    url: https://api.piramidal.ai
  - status: 404
    url: https://piramidal.ai/llms.txt
  - status: 200
    url: https://trust.piramidal.ai
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Piramidal provides a clinical‑grade EEG agent that monitors, flags and reviews EEG recordings in real time, and an enterprise AI infrastructure for real‑time tracking of hundreds of EEGs. The products are built on a large EEG foundation model and are aimed at neurology clinicians and healthcare organizations that need scalable, device‑agnostic EEG monitoring. The company reports that its models improve seizure detection accuracy and reduce false alarms compared with existing commercial software.
image: https://piramidal.ai/og.jpg
layout: provider
modified: '2026-12-23'
name: Piramidal
nav: Providers
network: true
overview: 'Piramidal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include EEG, AI Infrastructure, Clinical Monitoring, Neurology, and Foundation Models.


  Piramidal''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 12.1
      score: 5.5
      weight: 0.15
    base: 7.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.19
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Piramidal Domain Security
  slug: piramidal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Piramidal Trust Center
  slug: piramidal-trust-center
  summary_line: trust center published
slug: piramidal
tags:
- EEG
- AI Infrastructure
- Clinical Monitoring
- Neurology
- Foundation Models
website: https://piramidal.ai
---
