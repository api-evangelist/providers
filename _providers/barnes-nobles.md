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
    agentic_commerce: platform
    auth_clarity: served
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
  score: 7.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 10
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.barnesandnoble.com/terms/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.barnesandnoble.com/terms/privacy-policy
- group: agent
  href: https://artifacts.apis.io/barnes-nobles/well-known/barnes-nobles-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/barnes-nobles-well-known.yml
- group: other
  href: https://artifacts.apis.io/barnes-nobles/hosts/barnes-nobles-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/barnes-nobles-hosts.yml
- group: build
  href: https://artifacts.apis.io/barnes-nobles/integrations/barnes-nobles-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/barnes-nobles-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/barnes-nobles/vendors/barnes-nobles-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/barnes-nobles-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.barnesandnoble.com/
- group: auth
  href: https://artifacts.apis.io/barnes-nobles/security/barnes-nobles-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barnes-nobles-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BarnesandNoble
- group: company
  title: ''
  type: Website
  url: https://www.barnesandnoble.com/
- group: company
  title: ''
  type: BNPress
  url: https://press.barnesandnoble.com/
- group: company
  title: ''
  type: Blog
  url: https://www.barnesandnoble.com/blog/
- group: auth
  title: ''
  type: Compliance
  url: ''
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.barnesandnoble.com/
  reason: no-developer-program
  state: none
created: '2026-05-05'
description: Barnes & Noble is the largest retail bookseller in the United States and the operator of the Nook digital reading platform. Barnes & Noble does not currently publish a public general-purpose developer portal. Trade and affiliate partners integrate through B&N's affiliate program, the B&N Press self-publishing platform for independent authors, EDI-based wholesale channels with publishers, and the Nook content distribution and reading ecosystem.
features:
- description: Affiliate partners earn commissions on referred purchases via Barnes & Noble's affiliate program, currently administered through partner networks.
  name: Affiliate Program
- description: B&N Press lets independent authors publish ebooks for the Nook platform and print-on-demand paperbacks for distribution through Barnes & Noble channels.
  name: B&N Press Self-Publishing
- description: Nook ebooks and audiobooks are distributed and rendered through the Nook iOS, Android, and web apps and Nook GlowLight devices.
  name: Nook Reading Ecosystem
- description: Trade publishers exchange purchase orders, ASNs, invoices, and returns with Barnes & Noble using x12 EDI transactions.
  name: Wholesale and EDI
- description: B&N runs educator discount and bulk-order programs for schools, libraries, and institutional buyers.
  name: Educator and Library Programs
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/barnes-nobles.png
layout: provider
modified: '2026-05-16'
name: Barnes & Noble
nav: Providers
network: true
overview: 'Barnes & Noble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retail, Books, Publishing, Ebooks, and Fortune 500.


  Barnes & Noble''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.8
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.7
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/barnes-nobles/barnes-nobles-2026-06-20T173038.png
security:
- kind: domain-security
  name: Barnes & Noble Domain Security
  slug: barnes-nobles-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: barnes-nobles
tags:
- Retail
- Books
- Publishing
- Ebooks
- Fortune 500
use_cases:
- description: Publishers, review sites, and influencers earn commissions on Barnes & Noble book sales through affiliate referrals.
  name: Affiliate Marketing
- description: Authors self-publish ebooks and paperbacks to the Nook store and B&N retail channels via B&N Press.
  name: Independent Author Publishing
- description: Publishers and distributors integrate purchase order, fulfillment, and returns processing with Barnes & Noble via EDI.
  name: Publisher Wholesale Integration
- description: Schools, libraries, and education institutions order books, curriculum kits, and Nook content via dedicated B&N education programs.
  name: Educational Bulk Procurement
website: https://www.barnesandnoble.com/
---
