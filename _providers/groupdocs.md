---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: GroupDocs provides a suite of document processing APIs across multiple platforms. Documentation is available at the Docs site.
  name: GroupDocs API
  slug: groupdocs-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/groupdocs/plans/groupdocs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/groupdocs-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/groupdocs/llms/groupdocs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/groupdocs-llms.txt
- group: other
  href: https://artifacts.apis.io/groupdocs/hosts/groupdocs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/groupdocs-hosts.yml
- group: build
  href: https://artifacts.apis.io/groupdocs/packages/groupdocs-packages.yml
  title: ''
  type: SDKs
  url: packages/groupdocs-packages.yml
- group: build
  href: https://artifacts.apis.io/groupdocs/packages/groupdocs-packages.yml
  title: ''
  type: Packages
  url: packages/groupdocs-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.groupdocs.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.groupdocs.com/legal/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.groupdocs.com/
- group: auth
  title: ''
  type: Security
  url: https://about.groupdocs.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://purchase.groupdocs.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://blog.groupdocs.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.groupdocs.com/
- group: auth
  href: https://artifacts.apis.io/groupdocs/security/groupdocs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/groupdocs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://groupdocs.com/
- group: commercial
  href: https://artifacts.apis.io/groupdocs/terms/groupdocs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/groupdocs-terms-of-service.yml
created: '2026-10-20'
description: GroupDocs provides document processing SDKs and APIs for .NET, Java, and other platforms, enabling developers to load, assemble, search, convert, annotate, compare, and sign PDF documents, spreadsheets, presentations, images, ebooks, and more. Their solutions cover conversion, viewing, parsing, comparison, watermarking, metadata, merging, assembly, redaction, signature, search, editing, annotation, classification, and more, with extensive language support and cloud services.
layout: provider
modified: '2026-10-20'
name: GroupDocs
nav: Providers
network: true
overview: 'GroupDocs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Document Processing, SDK, .NET, Java, and Conversion.


  GroupDocs'' developer surface includes pricing, engineering blog, documentation, and 12 more developer resources.'
plans:
- name: GroupDocs Plans Pricing
  plan_count: 30
  slug: groupdocs-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 23.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.51
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 60.7
    operational_transparency: 23.8
  previous_composite: 23.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/groupdocs/groupdocs-2026-11-03T133106.png
security:
- kind: domain-security
  name: GroupDocs Domain Security
  slug: groupdocs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: groupdocs
tags:
- Document Processing
- SDK
- .NET
- Java
- Conversion
- Viewer
- Annotation
website: https://groupdocs.com/
---
