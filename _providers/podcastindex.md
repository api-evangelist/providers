---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Podcast Index LLC Agentic Access
  operation_count: 52
  slug: podcastindex-agentic-access
  summary_line: 52 operations · 4 acting
api_count: 2
apis:
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: 'Add new podcast feeds to the index. **NOTE**: To add to the index, the API Key must have write or publisher permissions.'
  name: PodcastIndex Add API
  slug: podcastindex-add-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: The Apple Replacement API from PodcastIndex — 2 operation(s) for apple replacement.
  name: PodcastIndex Apple Replacement API
  slug: podcastindex-apple-replacement-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: Categories used by the Podcast Index
  name: PodcastIndex Categories API
  slug: podcastindex-categories-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: Find details about one or more episodes of a podcast or podcasts.
  name: PodcastIndex Episodes API
  slug: podcastindex-episodes-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: Notify the index that a feed has changed
  name: PodcastIndex Hub API
  slug: podcastindex-hub-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: Find details about a Podcast and its feed.
  name: PodcastIndex Podcasts API
  slug: podcastindex-podcasts-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  conformant_ops: 0
  description: Find recent additions to the index
  name: PodcastIndex Recent API
  slug: podcastindex-recent-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: Search the index
  name: PodcastIndex Search API
  slug: podcastindex-search-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: The Static Data API from PodcastIndex — 11 operation(s) for static data.
  name: PodcastIndex Static Data API
  slug: podcastindex-static-data-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: Statistics for items in the Podcast Index
  name: PodcastIndex Stats API
  slug: podcastindex-stats-api
- baseURL: https://api.podcastindex.org/api/1.0
  baseurl_source: declared
  description: The podcast's "Value for Value" information
  name: PodcastIndex Value API
  slug: podcastindex-value-api
artifact_total: 33
collections:
- collection_type: open
  name: PodcastIndex.org Add API
  slug: open-podcastindex-add-api
- collection_type: open
  name: PodcastIndex.org Add Apple Replacement API
  slug: open-podcastindex-apple-replacement-api
- collection_type: open
  name: PodcastIndex.org Add Categories API
  slug: open-podcastindex-categories-api
- collection_type: open
  name: PodcastIndex.org Add Episodes API
  slug: open-podcastindex-episodes-api
- collection_type: open
  name: PodcastIndex.org Add Hub API
  slug: open-podcastindex-hub-api
- collection_type: open
  name: PodcastIndex.org Add Podcasts API
  slug: open-podcastindex-podcasts-api
- collection_type: open
  name: PodcastIndex.org Add Recent API
  slug: open-podcastindex-recent-api
- collection_type: open
  name: PodcastIndex.org Add Search API
  slug: open-podcastindex-search-api
- collection_type: open
  name: PodcastIndex.org Add Static Data API
  slug: open-podcastindex-static-data-api
- collection_type: open
  name: PodcastIndex.org Add Stats API
  slug: open-podcastindex-stats-api
- collection_type: open
  name: PodcastIndex.org Add Value API
  slug: open-podcastindex-value-api
- collection_type: open
  name: PodcastIndex.org API
  slug: open-podcastindex
common:
- group: design
  href: https://artifacts.apis.io/podcastindex/rules/podcastindex-rules.yml
  title: ''
  type: Spectral
  url: rules/podcastindex-rules.yml
- group: design
  href: https://artifacts.apis.io/podcastindex/json-ld/podcastindex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/podcastindex-context.jsonld
- group: design
  href: https://artifacts.apis.io/podcastindex/vocabulary/podcastindex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/podcastindex-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/podcastindex/data-model/podcastindex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/podcastindex-data-model.yml
- group: design
  href: https://artifacts.apis.io/podcastindex/errors/podcastindex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/podcastindex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/podcastindex/conformance/podcastindex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/podcastindex-conformance.yml
- group: other
  href: https://artifacts.apis.io/podcastindex/overlays/podcastindex-apple-replacement-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/podcastindex-apple-replacement-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/podcastindex/well-known/podcastindex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/podcastindex-well-known.yml
- group: other
  href: https://artifacts.apis.io/podcastindex/hosts/podcastindex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/podcastindex-hosts.yml
- group: other
  href: https://artifacts.apis.io/podcastindex/vendors/podcastindex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/podcastindex-vendors.yml
- group: build
  href: https://artifacts.apis.io/podcastindex/packages/podcastindex-packages.yml
  title: ''
  type: SDKs
  url: packages/podcastindex-packages.yml
- group: build
  href: https://artifacts.apis.io/podcastindex/packages/podcastindex-packages.yml
  title: ''
  type: Packages
  url: packages/podcastindex-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://api.podcastindex.org/signup
- group: commercial
  href: https://artifacts.apis.io/podcastindex/plans/podcastindex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podcastindex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/podcastindex/rate-limits/podcastindex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/podcastindex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/podcastindex/finops/podcastindex-finops.yml
  title: ''
  type: FinOps
  url: finops/podcastindex-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://podcastindex.org/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/Podcastindex-org/docs-api/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/Podcastindex-org/docs-api/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/podcastindex/agentic-access/podcastindex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/podcastindex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/podcastindex/security/podcastindex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podcastindex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/podcastindex/authentication/podcastindex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/podcastindex-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/podcast-index
- group: company
  title: ''
  type: Website
  url: https://podcastindex.org/
- group: docs
  title: ''
  type: Documentation
  url: https://podcastindex-org.github.io/docs-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Podcastindex-org
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Podcastindex-org/docs-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://github.com/Podcastindex-org/legal/blob/main/TermsOfService.md
- group: build
  title: ''
  type: Integrations
  url: https://podcastindex.org/integrations
- group: commercial
  href: https://artifacts.apis.io/podcastindex/terms/podcastindex-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/podcastindex-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/podcastindex/eligibility/podcastindex-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/podcastindex-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/podcastindex/data-license/podcastindex-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/podcastindex-data-license.yml
created: '2025-05-02'
description: Podcast Index is an open, independent platform that preserves, protects, and extends the podcasting ecosystem. It offers a comprehensive, freely accessible database of podcast feeds, episodes, and metadata, enabling developers to build innovative podcast applications without the burden of indexing or data management. The service provides APIs for searching, retrieving, adding, and analyzing podcasts, supporting both open‑source and commercial use cases.
finops:
- has_sources: false
  method: generated
  name: Podcast Index LLC Finops
  primary_unit: request
  service_category: API
  slug: podcastindex-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/podcastindex.png
json_schemas:
- name: podcasts_batch_byguid
  property_count: 0
  slug: podcastindex-podcasts-batch-byguid
- name: value_batch_byepisodeguid
  property_count: 0
  slug: podcastindex-value-batch-byepisodeguid
jsonld:
- class_count: 47
  name: Podcastindex Context
  property_count: 146
  slug: podcastindex-context
layout: provider
modified: '2026-10-06'
name: Podcast Index LLC
nav: Providers
network: true
overview: 'Podcast Index LLC publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including PodcastIndex Add API, PodcastIndex Apple Replacement API, PodcastIndex Categories API, and 8 more. Tagged areas include Podcasts, Podcast Index, Discovery, Open Data, and OpenAPI.


  The Podcast Index LLC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Podcast Index LLC''s developer surface includes signup flow, engineering blog, authentication, documentation, and 28 more developer resources.'
plans:
- name: Podcast Index LLC Plans Pricing
  plan_count: 3
  slug: podcastindex-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Podcast Index LLC Rate Limits
  slug: podcastindex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Podcast Index LLC API Rules
  rule_count: 58
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 8
  slug: podcastindex-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 13.3
      score: 15.3
      weight: 0.15
    - against: base
      contribution: -4.36
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.82
  coverage:
    artifact_dirs: 32
    catalog_earned: 65.2
    catalog_earned_first_party: 0.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 79.8
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  open_source:
    applies: true
    score: 0.0
  previous_composite: 38.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/podcastindex/podcastindex-2026-10-11T192639.png
security:
- kind: authentication
  name: Podcast Index LLC Authentication
  slug: podcastindex-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Podcast Index LLC Domain Security
  slug: podcastindex-domain-security
  summary_line: TLSv1.3 · HSTS
slug: podcastindex
tags:
- Podcasts
- Podcast Index
- Discovery
- Open Data
- OpenAPI
- Free
website: https://podcastindex.org/
---
