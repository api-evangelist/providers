---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NAIC Agentic Access
  operation_count: 569
  slug: naic-agentic-access
  summary_line: 569 operations
api_count: 73
apis:
- description: The NAIC-operated SERFF (System for Electronic Rates & Forms Filing) platform exposes machine integration services to filers, state regulators and filing vendors. The SERFF Technical Support Checklist
  name: SERFF Web Services
  slug: serff-web-services
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: action entity resources exposed by the NAIC JSON:API.
  name: NAIC Action API
  slug: naic-action-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: base_field_override entity resources exposed by the NAIC JSON:API.
  name: NAIC Base Field Override API
  slug: naic-base-field-override-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: block entity resources exposed by the NAIC JSON:API.
  name: NAIC Block API
  slug: naic-block-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 9
  description: Reusable content blocks used to compose NAIC pages.
  name: NAIC Block Content API
  slug: naic-block-content-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: block_content_type entity resources exposed by the NAIC JSON:API.
  name: NAIC Block Content Type API
  slug: naic-block-content-type-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: classy_paragraphs_style entity resources exposed by the NAIC JSON:API.
  name: NAIC Classy Paragraphs Style API
  slug: naic-classy-paragraphs-style-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: Comment entities.
  name: NAIC Comment API
  slug: naic-comment-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: comment_type entity resources exposed by the NAIC JSON:API.
  name: NAIC Comment Type API
  slug: naic-comment-type-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: Site-wide configuration content, including the sitewide alert.
  name: NAIC Config Pages API
  slug: naic-config-pages-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: config_pages_type entity resources exposed by the NAIC JSON:API.
  name: NAIC Config Pages Type API
  slug: naic-config-pages-type-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: configurable_language entity resources exposed by the NAIC JSON:API.
  name: NAIC Configurable Language API
  slug: naic-configurable-language-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: crop entity resources exposed by the NAIC JSON:API.
  name: NAIC Crop API
  slug: naic-crop-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: crop_type entity resources exposed by the NAIC JSON:API.
  name: NAIC Crop Type API
  slug: naic-crop-type-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: date_format entity resources exposed by the NAIC JSON:API.
  name: NAIC Date Format API
  slug: naic-date-format-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: The JSON:API entry point.
  name: NAIC Discovery API
  slug: naic-discovery-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: editor entity resources exposed by the NAIC JSON:API.
  name: NAIC Editor API
  slug: naic-editor-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: embed_button entity resources exposed by the NAIC JSON:API.
  name: NAIC Embed Button API
  slug: naic-embed-button-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: entity_browser entity resources exposed by the NAIC JSON:API.
  name: NAIC Entity Browser API
  slug: naic-entity-browser-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: entity_extra_field entity resources exposed by the NAIC JSON:API.
  name: NAIC Entity Extra Field API
  slug: naic-entity-extra-field-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: entity_form_display entity resources exposed by the NAIC JSON:API.
  name: NAIC Entity Form Display API
  slug: naic-entity-form-display-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: entity_form_mode entity resources exposed by the NAIC JSON:API.
  name: NAIC Entity Form Mode API
  slug: naic-entity-form-mode-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 1
  description: entity_view_display entity resources exposed by the NAIC JSON:API.
  name: NAIC Entity View Display API
  slug: naic-entity-view-display-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: entity_view_mode entity resources exposed by the NAIC JSON:API.
  name: NAIC Entity View Mode API
  slug: naic-entity-view-mode-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: Event entities.
  name: NAIC Event Entity API
  slug: naic-event-entity-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  conformant_ops: 3
  description: Feeds importer configuration for state contacts, departments and meeting calendars.
  name: NAIC Feeds Feed API
  slug: naic-feeds-feed-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: feeds_feed_type entity resources exposed by the NAIC JSON:API.
  name: NAIC Feeds Feed Type API
  slug: naic-feeds-feed-type-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: feeds_subscription entity resources exposed by the NAIC JSON:API.
  name: NAIC Feeds Subscription API
  slug: naic-feeds-subscription-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: field_config entity resources exposed by the NAIC JSON:API.
  name: NAIC Field Config API
  slug: naic-field-config-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: field_storage_config entity resources exposed by the NAIC JSON:API.
  name: NAIC Field Storage Config API
  slug: naic-field-storage-config-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: Uploaded file entities backing the media entities.
  name: NAIC File API
  slug: naic-file-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: filter_format entity resources exposed by the NAIC JSON:API.
  name: NAIC Filter Format API
  slug: naic-filter-format-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: image_style entity resources exposed by the NAIC JSON:API.
  name: NAIC Image Style API
  slug: naic-image-style-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: imce_profile entity resources exposed by the NAIC JSON:API.
  name: NAIC Imce Profile API
  slug: naic-imce-profile-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: language_content_settings entity resources exposed by the NAIC JSON:API.
  name: NAIC Language Content Settings API
  slug: naic-language-content-settings-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: layout_builder_browser_block entity resources exposed by the NAIC JSON:API.
  name: NAIC Layout Builder Browser Block API
  slug: naic-layout-builder-browser-block-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: layout_builder_browser_blockcat entity resources exposed by the NAIC JSON:API.
  name: NAIC Layout Builder Browser Blockcat API
  slug: naic-layout-builder-browser-blockcat-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: linkit_profile entity resources exposed by the NAIC JSON:API.
  name: NAIC Linkit Profile API
  slug: naic-linkit-profile-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: Media entities — documents (PDF publications, reports), images, video and audio.
  name: NAIC Media API
  slug: naic-media-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: media_type entity resources exposed by the NAIC JSON:API.
  name: NAIC Media Type API
  slug: naic-media-type-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: menu entity resources exposed by the NAIC JSON:API.
  name: NAIC Menu API
  slug: naic-menu-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: Site navigation menu links.
  name: NAIC Menu Link Content API
  slug: naic-menu-link-content-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: metatag_defaults entity resources exposed by the NAIC JSON:API.
  name: NAIC Metatag Defaults API
  slug: naic-metatag-defaults-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: Drupal content nodes — the NAIC's articles, committee pages, publications pages, state insurance department contacts, newsletters, calendars and generic pages.
  name: NAIC Node API
  slug: naic-node-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: node_type entity resources exposed by the NAIC JSON:API.
  name: NAIC Node Type API
  slug: naic-node-type-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: Paragraph entities — the composable page building blocks.
  name: NAIC Paragraph API
  slug: naic-paragraph-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: paragraphs_type entity resources exposed by the NAIC JSON:API.
  name: NAIC Paragraphs Type API
  slug: naic-paragraphs-type-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: path_alias entity resources exposed by the NAIC JSON:API.
  name: NAIC Path Alias API
  slug: naic-path-alias-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: pathauto_pattern entity resources exposed by the NAIC JSON:API.
  name: NAIC Pathauto Pattern API
  slug: naic-pathauto-pattern-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: print_engine entity resources exposed by the NAIC JSON:API.
  name: NAIC Print Engine API
  slug: naic-print-engine-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: rdf_mapping entity resources exposed by the NAIC JSON:API.
  name: NAIC Rdf Mapping API
  slug: naic-rdf-mapping-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: redirect entity resources exposed by the NAIC JSON:API.
  name: NAIC Redirect API
  slug: naic-redirect-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: rest_resource_config entity resources exposed by the NAIC JSON:API.
  name: NAIC Rest Resource Config API
  slug: naic-rest-resource-config-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: search_api_index entity resources exposed by the NAIC JSON:API.
  name: NAIC Search API Index API
  slug: naic-search-api-index-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: search_api_server entity resources exposed by the NAIC JSON:API.
  name: NAIC Search API Server API
  slug: naic-search-api-server-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: search_api_task entity resources exposed by the NAIC JSON:API.
  name: NAIC Search API Task API
  slug: naic-search-api-task-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: settings entity resources exposed by the NAIC JSON:API.
  name: NAIC Settings API
  slug: naic-settings-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: shortcut entity resources exposed by the NAIC JSON:API.
  name: NAIC Shortcut API
  slug: naic-shortcut-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: shortcut_set entity resources exposed by the NAIC JSON:API.
  name: NAIC Shortcut Set API
  slug: naic-shortcut-set-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: simple_sitemap entity resources exposed by the NAIC JSON:API.
  name: NAIC Simple Sitemap API
  slug: naic-simple-sitemap-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: simple_sitemap_engine entity resources exposed by the NAIC JSON:API.
  name: NAIC Simple Sitemap Engine API
  slug: naic-simple-sitemap-engine-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: simple_sitemap_type entity resources exposed by the NAIC JSON:API.
  name: NAIC Simple Sitemap Type API
  slug: naic-simple-sitemap-type-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: slick entity resources exposed by the NAIC JSON:API.
  name: NAIC Slick API
  slug: naic-slick-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: Controlled vocabularies — model laws, insurance types, states, committees, publications, research topics and the rest of the NAIC's classification terms.
  name: NAIC Taxonomy Term API
  slug: naic-taxonomy-term-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: taxonomy_vocabulary entity resources exposed by the NAIC JSON:API.
  name: NAIC Taxonomy Vocabulary API
  slug: naic-taxonomy-vocabulary-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: toolbar_menu_element entity resources exposed by the NAIC JSON:API.
  name: NAIC Toolbar Menu Element API
  slug: naic-toolbar-menu-element-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: User entities (public fields only for anonymous callers).
  name: NAIC User API
  slug: naic-user-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: user_role entity resources exposed by the NAIC JSON:API.
  name: NAIC User Role API
  slug: naic-user-role-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: view entity resources exposed by the NAIC JSON:API.
  name: NAIC View API
  slug: naic-view-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: webform entity resources exposed by the NAIC JSON:API.
  name: NAIC Webform API
  slug: naic-webform-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: webform_options entity resources exposed by the NAIC JSON:API.
  name: NAIC Webform Options API
  slug: naic-webform-options-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: webform_submission entity resources exposed by the NAIC JSON:API.
  name: NAIC Webform Submission API
  slug: naic-webform-submission-api
- baseURL: https://services.serff.com/
  baseurl_source: declared
  description: workflow entity resources exposed by the NAIC JSON:API.
  name: NAIC Workflow API
  slug: naic-workflow-api
artifact_total: 90
collections:
- collection_type: open
  name: NAIC Content JSON:API
  slug: open-naic-content-jsonapi
common:
- group: design
  href: https://artifacts.apis.io/naic/rules/naic-rules.yml
  title: ''
  type: Spectral
  url: rules/naic-rules.yml
- group: design
  href: https://artifacts.apis.io/naic/json-ld/naic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/naic-context.jsonld
- group: design
  href: https://artifacts.apis.io/naic/vocabulary/naic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/naic-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/naic/lifecycle/naic-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/naic-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/naic/overlays/naic-base-field-override-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/naic-base-field-override-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/naic/hosts/naic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/naic-hosts.yml
- group: other
  href: https://artifacts.apis.io/naic/vendors/naic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/naic-vendors.yml
- group: agent
  href: https://artifacts.apis.io/naic/agentic-access/naic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/naic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/naic/security/naic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/naic-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/naic/llms/naic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/naic-llms.txt
- group: design
  href: https://artifacts.apis.io/naic/conventions/naic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/naic-conventions.yml
- group: design
  href: https://artifacts.apis.io/naic/errors/naic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/naic-problem-types.yml
- group: build
  href: https://artifacts.apis.io/naic/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: design
  href: https://artifacts.apis.io/naic/data-model/naic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/naic-data-model.yml
- group: design
  href: https://artifacts.apis.io/naic/conformance/naic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/naic-conformance.yml
- group: design
  href: https://artifacts.apis.io/naic/lifecycle/naic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/naic-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/naic/mcp/naic-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/naic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/naic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://content.naic.org/
- group: company
  title: ''
  type: About
  url: https://content.naic.org/about
- group: company
  title: ''
  type: Blog
  url: https://content.naic.org/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://content.naic.org/insurance-topics
- group: other
  title: ''
  type: Publications
  url: https://content.naic.org/publications
- group: start
  title: ''
  type: Portal
  url: https://www.serff.com/
- group: start
  title: ''
  type: Portal
  url: https://sbs.naic.org/
- group: start
  title: ''
  type: Portal
  url: https://isiteplus.naic.org/iSiteUI/faces/pages/Home.xhtml
- group: start
  title: ''
  type: Portal
  url: https://insdata.naic.org/
- group: docs
  title: ''
  type: Documentation
  url: https://content.naic.org/insurance-topics/financial-data-repository
- group: docs
  title: ''
  type: Documentation
  url: https://content.naic.org/cis_consumer_information.htm
- group: docs
  title: ''
  type: Documentation
  url: https://content.naic.org/sites/default/files/naic-technology-services-products-catalog.pdf
- group: operate
  title: ''
  type: Support
  url: https://content.naic.org/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://content.naic.org/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://content.naic.org/application/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://content.naic.org/privacy_statement.htm
- group: commercial
  href: https://artifacts.apis.io/naic/terms/naic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/naic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/naic/privacy/naic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/naic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/naic/eligibility/naic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/naic-eligibility.yml
created: '2026-07-25'
description: 'The National Association of Insurance Commissioners (NAIC) is the U.S. standard-setting and regulatory support organization created and governed by the chief insurance regulators of the 50 states, the District of Columbia and five territories. It is not a carrier and not a federal regulator - under the McCarran-Ferguson settlement the United States has no national insurance supervisor, so the NAIC is the coordinating body through which state-based regulation is made uniform. It writes the model laws, accounting practices and Annual Statement Blanks that every admitted insurer files against, operates the Financial Data Repository behind those filings, and runs the market infrastructure the industry actually transacts on: SERFF for electronic rate and form filing, State Based Systems (SBS) for producer and company licensing in roughly thirty jurisdictions, iSite+ and myNAIC for regulator analytics, OPTins for premium tax, and consumer-facing lookups such as the Consumer Information
  Source and the Life Insurance Policy Locator. Its lines of business span property and casualty, life and annuity, health, title and fraternal across the United States. Its API posture is partner-gated and closed: there is no developer portal at developer/developers/docs.naic.org (all NXDOMAIN), no documented self-serve API, and no downloadable OpenAPI anywhere on naic.org or serff.com. SERFF does operate real integration services - Legacy SPI (two-way PUSH/PULL), Legacy SIS (one-way PULL) and a Modernized Data API (one-way PULL), in PROD and BETA - but they are named only on a support checklist, provisioned by emailing wsrequest@naic.org, and fronted by Okta login walls. Bulk regulatory data is licensed by contract through idp@naic.org rather than served over an API. There is, however, one real and entirely undocumented public machine surface: content.naic.org runs Drupal 11 and serves a live, anonymously readable JSON:API v1.1 at /jsonapi, whose resource index enumerates 284 resource
  types and exposes the model law corpus with its MDL numbers, the state insurance department regulator directory, committees, insurance topics, publications, CIPR research and the newsroom. The NAIC also publishes a first-party llms.txt declaring AI usage preferences, attribution requirements and crawl limits - so its stated contract with automated consumers is more explicit than its contract with API developers.'
examples:
- key_count: 3
  name: NAIC Jsonapi Resource Index
  slug: naic-jsonapi-resource-index
- key_count: 5
  name: NAIC Node Article Example
  slug: naic-node-article-example
- key_count: 5
  name: NAIC Node State Department Contact Example
  slug: naic-node-state-department-contact-example
- key_count: 5
  name: NAIC Taxonomy Model Law Example
  slug: naic-taxonomy-model-law-example
- key_count: 3
  name: NAIC Taxonomy States Alabama Example
  slug: naic-taxonomy-states-alabama-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: CollectionDocument
  property_count: 5
  slug: naic-collection-document
- name: IndividualDocument
  property_count: 4
  slug: naic-individual-document
- name: ResourceIndex
  property_count: 3
  slug: naic-resource-index
jsonld:
- class_count: 9
  name: Naic Context
  property_count: 15
  slug: naic-context
layout: provider
modified: '2026-07-25'
name: NAIC
nav: Providers
network: true
overview: 'NAIC is listed with 73 APIs on the [APIs.io](https://apis.io/) network, including Action API, Base Field Override API, Block API, and 70 more. Tagged areas include Insurance, United States, Regulator, Market Infrastructure, and Insurance Regulation.


  The NAIC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NAIC''s developer surface includes code examples, engineering blog, documentation, developer portal, support, and 32 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: NAIC API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 7
  slug: naic-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 16.6
      score: 13.3
      weight: 0.15
    base: 37.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.31
  coverage:
    artifact_dirs: 33
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 34.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 56.5
    contract_governance: 22.0
    contract_quality: 34.8
    developer_ergonomics: 31.9
    discoverability: 78.6
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 37.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 73
      marker_coverage: 100.0
      total: 73
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/naic/naic-2026-08-07T184609.png
security:
- kind: authentication
  name: NAIC Authentication
  slug: naic-authentication
  summary_line: none/cookie/saml-oidc-sso · 0 schemes
- kind: domain-security
  name: NAIC Domain Security
  slug: naic-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: discover-and-query-the-naic-json-api-safely
  slug: naic-jsonapi-discovery
  url: https://artifacts.apis.io/naic/skills/naic-jsonapi-discovery.md
- name: look-up-an-naic-model-law
  slug: naic-model-law-lookup
  url: https://artifacts.apis.io/naic/skills/naic-model-law-lookup.md
- name: pull-the-state-insurance-regulator-directory
  slug: naic-state-regulator-directory
  url: https://artifacts.apis.io/naic/skills/naic-state-regulator-directory.md
slug: naic
tags:
- Insurance
- United States
- Regulator
- Market Infrastructure
- Insurance Regulation
- Property and Casualty
- Life Insurance
- Health Insurance
- Producer Licensing
- Rate and Form Filing
- Regulatory Reporting
- Standards Body
- Model Laws
- Regulatory Data
- Open Data
website: https://content.naic.org/
---
