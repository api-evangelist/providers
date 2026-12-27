---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Art Institute of Chicago Agentic Access
  operation_count: 103
  slug: art-institute-of-chicago-agentic-access
  summary_line: 103 operations
api_count: 1
apis:
- description: IIIF Image API 2.0-compliant service for delivering image binaries for artworks. Combine artwork.image_id with config.iiif_url returned by the Public API.
  name: IIIF Image API
  slug: iiif-image-api
- description: Nightly data dumps of the collection and related resources, published as JSON in a public GitHub repository. Recommended for bulk consumers instead of scraping the API.
  name: Bulk Data Dumps
  slug: bulk-data-dumps
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Roles agents can play in relation to an artwork.
  name: Art Institute of Chicago Agent Roles API
  slug: art-institute-of-chicago-agent-roles-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Classifications of agents (Individual, Corporate, etc.).
  name: Art Institute of Chicago Agent Types API
  slug: art-institute-of-chicago-agent-types-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: People and organizations (artists, makers, donors) associated with artworks.
  name: Art Institute of Chicago Agents API
  slug: art-institute-of-chicago-agents-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Magazine-style articles published by the museum.
  name: Art Institute of Chicago Articles API
  slug: art-institute-of-chicago-articles-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Convenience alias for agents flagged as artists.
  name: Art Institute of Chicago Artists API
  slug: art-institute-of-chicago-artists-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Date qualifier terms used on artworks.
  name: Art Institute of Chicago Artwork Date Qualifiers API
  slug: art-institute-of-chicago-artwork-date-qualifiers-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Place qualifier terms used on artworks.
  name: Art Institute of Chicago Artwork Place Qualifiers API
  slug: art-institute-of-chicago-artwork-place-qualifiers-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Classification of artwork types (Painting, Sculpture, etc.).
  name: Art Institute of Chicago Artwork Types API
  slug: art-institute-of-chicago-artwork-types-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Artworks from the Art Institute of Chicago collection (~120,000 records).
  name: Art Institute of Chicago Artworks API
  slug: art-institute-of-chicago-artworks-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Subject, department and style category terms.
  name: Art Institute of Chicago Category Terms API
  slug: art-institute-of-chicago-category-terms-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Articles inside digital publications.
  name: Art Institute of Chicago Digital Publication Articles API
  slug: art-institute-of-chicago-digital-publication-articles-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Online scholarly publications and catalogues.
  name: Art Institute of Chicago Digital Publications API
  slug: art-institute-of-chicago-digital-publications-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Lesson plans and resources for educators.
  name: Art Institute of Chicago Educator Resources API
  slug: art-institute-of-chicago-educator-resources-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Scheduled occurrences of an event.
  name: Art Institute of Chicago Event Occurrences API
  slug: art-institute-of-chicago-event-occurrences-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Recurring program series the events belong to.
  name: Art Institute of Chicago Event Programs API
  slug: art-institute-of-chicago-event-programs-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Public events at the museum.
  name: Art Institute of Chicago Events API
  slug: art-institute-of-chicago-events-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Past, current and upcoming exhibitions.
  name: Art Institute of Chicago Exhibitions API
  slug: art-institute-of-chicago-exhibitions-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Galleries inside the Art Institute of Chicago museum.
  name: Art Institute of Chicago Galleries API
  slug: art-institute-of-chicago-galleries-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Generic landing-style pages.
  name: Art Institute of Chicago Generic Pages API
  slug: art-institute-of-chicago-generic-pages-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Curated highlight items from the collection.
  name: Art Institute of Chicago Highlights API
  slug: art-institute-of-chicago-highlights-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Museum opening hours.
  name: Art Institute of Chicago Hours API
  slug: art-institute-of-chicago-hours-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Image assets (delivered via IIIF for binary data).
  name: Art Institute of Chicago Images API
  slug: art-institute-of-chicago-images-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Top-level landing pages of artic.edu.
  name: Art Institute of Chicago Landing Pages API
  slug: art-institute-of-chicago-landing-pages-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Audio tour stops and mobile-app sound content.
  name: Art Institute of Chicago Mobile Sounds API
  slug: art-institute-of-chicago-mobile-sounds-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Geographic places linked to artworks (uses Getty Thesaurus of Geographic Names).
  name: Art Institute of Chicago Places API
  slug: art-institute-of-chicago-places-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Official press releases from the museum.
  name: Art Institute of Chicago Press Releases API
  slug: art-institute-of-chicago-press-releases-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Print catalogues and books.
  name: Art Institute of Chicago Printed Publications API
  slug: art-institute-of-chicago-printed-publications-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Items for sale in the museum shop.
  name: Art Institute of Chicago Products API
  slug: art-institute-of-chicago-products-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: All museum publications (combined index).
  name: Art Institute of Chicago Publications API
  slug: art-institute-of-chicago-publications-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Cross-resource Elasticsearch-style search.
  name: Art Institute of Chicago Search API
  slug: art-institute-of-chicago-search-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Sections of online publications and catalogues.
  name: Art Institute of Chicago Sections API
  slug: art-institute-of-chicago-sections-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Microsites and online sites published by the museum.
  name: Art Institute of Chicago Sites API
  slug: art-institute-of-chicago-sites-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Sound assets and metadata.
  name: Art Institute of Chicago Sounds API
  slug: art-institute-of-chicago-sounds-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Static content pages of artic.edu.
  name: Art Institute of Chicago Static Pages API
  slug: art-institute-of-chicago-static-pages-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Long-form text content.
  name: Art Institute of Chicago Texts API
  slug: art-institute-of-chicago-texts-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Curated multi-stop museum tours.
  name: Art Institute of Chicago Tours API
  slug: art-institute-of-chicago-tours-api
- baseURL: https://api.artic.edu/api/v1
  baseurl_source: declared
  description: Video assets and metadata.
  name: Art Institute of Chicago Videos API
  slug: art-institute-of-chicago-videos-api
artifact_total: 111
collections:
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles API
  slug: open-art-institute-of-chicago-agent-roles-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Agent Types API
  slug: open-art-institute-of-chicago-agent-types-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Agents API
  slug: open-art-institute-of-chicago-agents-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Articles API
  slug: open-art-institute-of-chicago-articles-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Artists API
  slug: open-art-institute-of-chicago-artists-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Artwork Date Qualifiers API
  slug: open-art-institute-of-chicago-artwork-date-qualifiers-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Artwork Place Qualifiers API
  slug: open-art-institute-of-chicago-artwork-place-qualifiers-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Artwork Types API
  slug: open-art-institute-of-chicago-artwork-types-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Artworks API
  slug: open-art-institute-of-chicago-artworks-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Category Terms API
  slug: open-art-institute-of-chicago-category-terms-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Digital Publication Articles API
  slug: open-art-institute-of-chicago-digital-publication-articles-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Digital Publications API
  slug: open-art-institute-of-chicago-digital-publications-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Educator Resources API
  slug: open-art-institute-of-chicago-educator-resources-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Event Occurrences API
  slug: open-art-institute-of-chicago-event-occurrences-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Event Programs API
  slug: open-art-institute-of-chicago-event-programs-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Events API
  slug: open-art-institute-of-chicago-events-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Exhibitions API
  slug: open-art-institute-of-chicago-exhibitions-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Galleries API
  slug: open-art-institute-of-chicago-galleries-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Generic Pages API
  slug: open-art-institute-of-chicago-generic-pages-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Highlights API
  slug: open-art-institute-of-chicago-highlights-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Hours API
  slug: open-art-institute-of-chicago-hours-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Images API
  slug: open-art-institute-of-chicago-images-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Landing Pages API
  slug: open-art-institute-of-chicago-landing-pages-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Mobile Sounds API
  slug: open-art-institute-of-chicago-mobile-sounds-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Places API
  slug: open-art-institute-of-chicago-places-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Press Releases API
  slug: open-art-institute-of-chicago-press-releases-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Printed Publications API
  slug: open-art-institute-of-chicago-printed-publications-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Products API
  slug: open-art-institute-of-chicago-products-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Publications API
  slug: open-art-institute-of-chicago-publications-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Search API
  slug: open-art-institute-of-chicago-search-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Sections API
  slug: open-art-institute-of-chicago-sections-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Sites API
  slug: open-art-institute-of-chicago-sites-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Sounds API
  slug: open-art-institute-of-chicago-sounds-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Static Pages API
  slug: open-art-institute-of-chicago-static-pages-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Texts API
  slug: open-art-institute-of-chicago-texts-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Tours API
  slug: open-art-institute-of-chicago-tours-api
- collection_type: open
  name: Art Institute of Chicago Public Agent Roles Videos API
  slug: open-art-institute-of-chicago-videos-api
- collection_type: open
  name: Art Institute of Chicago Public API
  slug: open-art-institute-of-chicago
common:
- group: company
  title: ''
  type: Website
  url: https://www.artic.edu/
- group: commercial
  href: https://artifacts.apis.io/art-institute-of-chicago/plans/art-institute-of-chicago-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/art-institute-of-chicago-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/art-institute-of-chicago/rules/art-institute-of-chicago-rules.yml
  title: ''
  type: Spectral
  url: rules/art-institute-of-chicago-rules.yml
- group: design
  href: https://artifacts.apis.io/art-institute-of-chicago/rules/art-institute-of-chicago-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/art-institute-of-chicago-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/art-institute-of-chicago/vocabulary/art-institute-of-chicago-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/art-institute-of-chicago-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/art-institute-of-chicago/data-model/art-institute-of-chicago-data-model.yml
  title: ''
  type: DataModel
  url: data-model/art-institute-of-chicago-data-model.yml
- group: design
  href: https://artifacts.apis.io/art-institute-of-chicago/errors/art-institute-of-chicago-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/art-institute-of-chicago-problem-types.yml
- group: design
  href: https://artifacts.apis.io/art-institute-of-chicago/conformance/art-institute-of-chicago-conformance.yml
  title: ''
  type: Conformance
  url: conformance/art-institute-of-chicago-conformance.yml
- group: other
  href: https://artifacts.apis.io/art-institute-of-chicago/overlays/art-institute-of-chicago-agent-roles-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/art-institute-of-chicago-agent-roles-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/art-institute-of-chicago/hosts/art-institute-of-chicago-hosts.yml
  title: ''
  type: Hosts
  url: hosts/art-institute-of-chicago-hosts.yml
- group: other
  href: https://artifacts.apis.io/art-institute-of-chicago/vendors/art-institute-of-chicago-vendors.yml
  title: ''
  type: Vendors
  url: vendors/art-institute-of-chicago-vendors.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/art-institute-of-chicago/api-data/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/art-institute-of-chicago/api-data/blob/master/CODE_OF_CONDUCT.md
- group: agent
  href: https://artifacts.apis.io/art-institute-of-chicago/agentic-access/art-institute-of-chicago-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/art-institute-of-chicago-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/art-institute-of-chicago/security/art-institute-of-chicago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/art-institute-of-chicago-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.artic.edu/blog
created: '2026-05-28'
description: The Art Institute of Chicago publishes an open, REST + Elasticsearch-style Public API for ~120,000 artworks plus agents (artists/makers), places, galleries, exhibitions, tours, mobile sounds, museum-shop products, publications, sections, sites, educator resources, digital and printed publications, and static archive images. Most data is CC0 1.0; descriptions and place data are CC-BY 4.0. No API key required; anonymous limit is 60 requests/minute per IP. Clients should send an AIC-User-Agent header for courtesy tracking. The canonical aggregator (Laravel) is open source on GitHub, and nightly bulk data dumps are published in a sibling repo.
examples:
- key_count: 4
  name: Art Institute of Chicago Agents List Example
  slug: art-institute-of-chicago-agents-list-example
- key_count: 4
  name: Art Institute of Chicago Artworks List Example
  slug: art-institute-of-chicago-artworks-list-example
- key_count: 4
  name: Art Institute of Chicago Exhibitions List Example
  slug: art-institute-of-chicago-exhibitions-list-example
- key_count: 5
  name: Art Institute of Chicago Exhibitions Search Example
  slug: art-institute-of-chicago-exhibitions-search-example
- key_count: 4
  name: Art Institute of Chicago Galleries List Example
  slug: art-institute-of-chicago-galleries-list-example
- key_count: 4
  name: Art Institute of Chicago Places List Example
  slug: art-institute-of-chicago-places-list-example
- key_count: 4
  name: Art Institute of Chicago Products List Example
  slug: art-institute-of-chicago-products-list-example
- key_count: 4
  name: Art Institute of Chicago Tours List Example
  slug: art-institute-of-chicago-tours-list-example
image: https://www.artic.edu/iiif/2/AIC-LOGO/full/300,/0/default.jpg
json_schemas:
- name: Agent
  property_count: 15
  slug: art-institute-of-chicago-agent
- name: Artwork
  property_count: 98
  slug: art-institute-of-chicago-artwork
- name: Config
  property_count: 2
  slug: art-institute-of-chicago-config
- name: Exhibition
  property_count: 25
  slug: art-institute-of-chicago-exhibition
- name: Gallery
  property_count: 14
  slug: art-institute-of-chicago-gallery
- name: GenericResource
  property_count: 7
  slug: art-institute-of-chicago-generic-resource
- name: Info
  property_count: 3
  slug: art-institute-of-chicago-info
- name: Pagination
  property_count: 6
  slug: art-institute-of-chicago-pagination
- name: Place
  property_count: 8
  slug: art-institute-of-chicago-place
- name: Product
  property_count: 19
  slug: art-institute-of-chicago-product
- name: SearchHit
  property_count: 6
  slug: art-institute-of-chicago-search-hit
- name: Tour
  property_count: 17
  slug: art-institute-of-chicago-tour
json_structures:
- name: Art Institute of Chicago Agent Structure
  property_count: 0
  slug: art-institute-of-chicago-agent-structure
- name: Art Institute of Chicago Artwork Structure
  property_count: 0
  slug: art-institute-of-chicago-artwork-structure
- name: Art Institute of Chicago Exhibition Structure
  property_count: 0
  slug: art-institute-of-chicago-exhibition-structure
- name: Art Institute of Chicago Gallery Structure
  property_count: 0
  slug: art-institute-of-chicago-gallery-structure
- name: Art Institute of Chicago Place Structure
  property_count: 0
  slug: art-institute-of-chicago-place-structure
- name: Art Institute of Chicago Product Structure
  property_count: 0
  slug: art-institute-of-chicago-product-structure
- name: Art Institute of Chicago Tour Structure
  property_count: 0
  slug: art-institute-of-chicago-tour-structure
jsonld:
- class_count: 29
  name: Art Institute Of Chicago Context
  property_count: 4
  slug: art-institute-of-chicago-context
layout: provider
modified: '2026-05-29'
name: Art Institute of Chicago
nav: Providers
network: true
overview: 'Art Institute of Chicago publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Agent Roles API, Agent Types API, Agents API, and 36 more. Tagged areas include Museums, Open Data, Cultural Heritage, IIIF, and Public APIs.


  The Art Institute of Chicago catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Art Institute of Chicago''s developer surface includes engineering blog and 15 more developer resources.'
plans:
- name: Art Institute of Chicago Plans Pricing
  plan_count: 1
  slug: art-institute-of-chicago-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Art Institute of Chicago Rate Limits
  slug: art-institute-of-chicago-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Art Institute of Chicago — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: art-institute-of-chicago-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Art Institute of Chicago API Rules
  rule_count: 11
  severity_counts:
    error: 7
    hint: 0
    info: 0
    warn: 4
  slug: art-institute-of-chicago-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 13.3
      score: 12.4
      weight: 0.15
    base: 35.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.75
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 31.8
    contract_quality: 74.8
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 35.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 37
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/art-institute-of-chicago/art-institute-of-chicago-2026-06-20T172440.png
security:
- kind: domain-security
  name: Art Institute of Chicago Domain Security
  slug: art-institute-of-chicago-domain-security
  summary_line: TLSv1.3 · DMARC
slug: art-institute-of-chicago
tags:
- Museums
- Open Data
- Cultural Heritage
- IIIF
- Public APIs
- Open Source
- Art
website: https://www.artic.edu/
---
